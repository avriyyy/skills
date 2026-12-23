"""Prepare OpenMarket MCP requests and analyze their JSON responses offline."""
import argparse
from datetime import datetime, timezone
import json
import math
import re
import statistics
import sys
import time

CONTEXT = {"1m": "15m", "5m": "1h", "15m": "1h", "30m": "4h",
           "1h": "4h", "4h": "1d", "1d": "1w", "1w": None}
LOOKBACK = {"1m": "4h", "5m": "20h", "15m": "48h", "1h": "168h",
            "4h": "28d", "1d": "120d", "1w": "364d"}
OM_INTERVAL = {"1m": "MINUTE", "5m": "FIVE_MINUTES", "15m": "FIFTEEN_MINUTES",
               "30m": "THIRTY_MINUTES", "1h": "HOUR", "4h": "FOUR_HOURS",
               "1d": "DAY", "1w": "WEEK"}


def resolve(pair, frame):
    match = re.fullmatch(r"(?:BINANCE:)?([A-Z0-9]{2,30})(\.P)?", pair.upper(), re.ASCII)
    tf = frame.lower()
    if not match or tf not in CONTEXT:
        raise ValueError("Use a Binance pair with optional .P and one of " + ", ".join(CONTEXT))
    raw, suffix = match.groups()
    return {"pair": raw + (suffix or ""), "rawSymbol": raw,
            "exchange": "BINANCE_FUTURES" if suffix else "BINANCE",
            "category": "PERPETUAL" if suffix else "SPOT", "interval": tf,
            "context_interval": CONTEXT[tf]}


def seconds(tf):
    return int(tf[:-1]) * {"m": 60, "h": 3600, "d": 86400, "w": 604800}[tf[-1]]


def aligned(ts, tf):
    # Weekly bars begin Monday.
    offset = 345600 if tf == "1w" else 0
    return (ts - offset) % seconds(tf) == 0


def iso(ts):
    return datetime.fromtimestamp(ts, timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def epoch(value):
    ts = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if ts.tzinfo is None:
        raise ValueError("Expected timestamp with UTC offset")
    return ts.timestamp()


def requests(market):
    """Build read-only inputs separately from the optional scratch chart request."""
    symbol, exchange, tf = market["rawSymbol"], market["exchange"], market["interval"]
    source = "15m" if tf == "30m" else tf
    def points(kind, interval, window):
        return {"rawSymbol": symbol, "exchanges": [exchange], "interval": interval,
                "type": kind, "detail": "full", "lookback": window}
    candles = [dict(points("TRADE_SIDE_AGNOSTIC_AGG", f, LOOKBACK[f]), gapfill=False)
               for f in (source, market["context_interval"]) if f]
    window = str(12 * seconds(tf) // 60) + "m"
    flow = [dict(points("TRADE_AGG", source, window), gapfill=False)]
    factor = seconds(tf) // seconds(source)
    selector = {"exchange": exchange, "symbol": symbol, "interval": source, "quote": "COIN"}
    profile = [{"metric": metric, "params": {"bars": 48 * factor}}
               for metric in ("poc", "value_area_low", "value_area_high")]
    queries = [{"metric": "book_imbalance", "params": {"pct": 0.25}}]
    if market["category"] == "PERPETUAL":
        flow.append(points("OPEN_INTEREST_AGG", source, window))
        queries += [{"metric": metric, "params": {"bars": 3 * factor}}
                    for metric in ("long_liquidations", "short_liquidations")]
        queries.append({"metric": "funding_rate"})
    return {"candles": candles, "flow": flow,
            "profile": {"selector": selector, "queries": profile},
            "context_metrics": {"selector": selector, "queries": queries},
            "chart_create": {"exchange": exchange, "symbol": symbol, "interval": tf, "scratch": True}}


def paired_bars(rows):
    """Aggregate complete UTC half hours, allowing a partial current bar."""
    result = []
    for t, o, h, low, c, v in rows:
        start = t - t % 1800
        if t == start:
            result.append([start, o, h, low, c, v])
        elif result:
            bar = result[-1]
            bar[2:] = [max(bar[2], h), min(bar[3], low), c, bar[5] + v]
    return result


def closed_flow(series, market, end):
    """Use matched closed bars for a three-bar move and the preceding window."""
    tf = market["interval"]
    source = "15m" if tf == "30m" else tf
    step, width = seconds(source), seconds(tf) * 3
    maps = {}
    for item in series:
        ident = item["id"]
        if ident["interval"] != OM_INTERVAL[source]:
            raise ValueError("Wrong flow interval")
        oi = ident["type"] == "OPEN_INTEREST_AGG"
        if oi and (market["category"] != "PERPETUAL" or item.get("unit") != "coin"):
            raise ValueError("Unexpected open interest venue or unit")
        key = "oi" if oi else ident["side"]
        if key not in ("BUY", "SELL", "oi") or key in maps:
            raise ValueError("Unexpected or duplicate flow series")
        ti = item["columns"].index("t")
        vi = item["columns"].index("close" if oi else "volume")
        events = maps[key] = {}
        for row in item["rows"]:
            t, value = epoch(row[ti]), float(row[vi])
            if not aligned(t, source) or t in events or value < 0 or not math.isfinite(value):
                raise ValueError("Invalid flow observation")
            events[t] = value
    def window(stop):
        start = stop - width
        times = range(int(start), int(stop), step)
        result = {"end_exclusive": iso(stop)}
        if all(t in maps.get(side, {}) for side in ("BUY", "SELL") for t in times):
            buy, sell = (sum(maps[side][t] for t in times) for side in ("BUY", "SELL"))
            if buy + sell:
                result.update(cvd_coin=round(buy - sell, 12), taker_buy_ratio=round(buy / (buy + sell), 5))
        oi = maps.get("oi", {})
        if oi.get(start - step) and stop - step in oi:
            result["oi_coin_change_pct"] = round(100 * (oi[stop-step] / oi[start-step] - 1), 5)
        return result
    return {"prior_3": window(end-width), "latest_3": window(end)}


def openmarket(market, data, now):
    """Read unmodified structuredContent objects supplied by an existing MCP connection."""
    frames = {}
    extra = []
    responses = data if isinstance(data, list) else [data]
    for series in (item for r in responses for item in r.get("data", r)["series"]):
        identity = series["id"]
        if any(identity[k] != market[k] for k in ("exchange", "category", "rawSymbol")):
            raise ValueError("Wrong venue, market type or pair")
        if identity["type"] in ("TRADE_AGG", "OPEN_INTEREST_AGG"):
            extra.append(series)
            continue
        if identity["type"] != "TRADE_SIDE_AGNOSTIC_AGG":
            raise ValueError("Expected trade candles")
        tf = next(k for k, v in OM_INTERVAL.items() if identity["interval"] == v)
        source = "15m" if market["interval"] == "30m" else market["interval"]
        if tf in frames or tf not in (source, market["context_interval"]):
            raise ValueError("Unexpected or duplicate timeframe")
        trade = epoch(series["summary"]["last_trade_at"])
        if not -5 <= now - trade <= 90:
            raise ValueError("Stale or future last trade")
        indices = [series["columns"].index(k) for k in ("t", "open", "high", "low", "close", "volume")]
        bars = [[row[i] for i in indices] for row in series["rows"]]
        frames[tf] = [[epoch(t), *values] for t, *values in bars]
        if not bars or not frames[tf][-1][0] <= trade < frames[tf][-1][0] + seconds(tf):
            raise ValueError("Last trade does not belong to latest bar")
    if market["interval"] == "30m" and "15m" in frames:
        rows = frames.pop("15m")
        summarize(rows, "15m", now)
        frames["30m"] = paired_bars([[r[0], *map(float, r[1:])] for r in rows])
    if market["interval"] not in frames:
        raise ValueError("Missing requested interval")
    end = frames[market["interval"]][-1][0]
    return frames, closed_flow(extra, market, end) if extra else None


def structure(bars, tr):
    """Mirror Uniflow Structure defaults. tr[j] belongs to bars[j+1]."""
    events = []
    for i in range(max(20, len(bars) - 40), len(bars)):
        prior = bars[i-20:i]
        top = max(b[2] for b in prior)
        bottom = min(b[3] for b in prior)
        t, o, high, low, c, _ = bars[i]
        mean_tr = statistics.mean(tr[i-15:i-1])
        if mean_tr <= 0 or (high > top and low < bottom):
            continue
        if low < bottom < c < top:
            event, price = "sweep_low", bottom
        elif bottom < c < top < high:
            event, price = "sweep_high", top
        elif c > top and c - o >= 0.6 * mean_tr:
            event, price = "break_up", top
        elif c < bottom and o - c >= 0.6 * mean_tr:
            event, price = "break_down", bottom
        else:
            continue
        events.append([iso(t), event, price])
    return events


def summarize(rows, tf, now, full=False, context_only=False):
    """Validate one series, reserving the open candle for the current trade reference."""
    step = seconds(tf)
    bars = []
    for t, *values in rows:
        o, h, low, c, vol = map(float, values)
        if not all(math.isfinite(v) for v in (o, h, low, c, vol)) or not (
                0 < low <= min(o, c) <= max(o, c) <= h and vol >= 0):
            raise ValueError("Invalid OHLCV")
        if bars and t != bars[-1][0] + step:
            raise ValueError("Missing, duplicate or unordered candle")
        if not aligned(t, tf):
            raise ValueError("Unexpected candle boundary")
        bars.append([t, o, h, low, c, vol])
    if not bars or not (bars[-1][0] <= now < bars[-1][0] + step):
        raise ValueError("Missing current candle for " + tf)
    live = bars.pop()
    if len(bars) < 28:
        if not context_only:
            raise ValueError("Need at least 28 closed execution bars for " + tf)
        return {"closed_count": len(bars), "limited_history": True,
                "context_check_required": "Verify broader swings on the chart before qualifying a setup",
                "closed_utc_ohlcv": [[iso(b[0]), *b[1:]] for b in bars]}
    tr = [max(high, prev[4]) - min(low, prev[4])
          for prev, (_, _, high, low, _, _) in zip(bars, bars[1:])]
    atr = statistics.mean(tr[:14])
    for value in tr[14:]:
        atr = (13 * atr + value) / 14
    median = statistics.median(row[5] for row in bars[-21:-1])
    pivots = []
    for i in range(2, len(bars) - 2):
        peers = bars[i-2:i] + bars[i+1:i+3]
        for idx, kind, sign in ((2, "H", 1), (3, "L", -1)):
            if all(sign * bars[i][idx] > sign * p[idx] for p in peers):
                pivots.append([iso(bars[i][0]), kind, bars[i][idx]])
    return {"closed_count": len(bars), "limited_history": len(bars) < 100,
            "closed_through_exclusive": iso(live[0]),
            "live_ohlcv": live[1:], "next_close": iso(live[0] + step),
            "atr14": float(f"{atr:.10g}"), "volume_vs_prior20_median": round(bars[-1][5]/median, 3) if median else None,
            "range_low_high": [min(b[3] for b in bars), max(b[2] for b in bars)],
            "confirmed_pivots": pivots[-12:], "structure_last40": structure(bars, tr),
            "closed_utc_ohlcv": [[iso(b[0]), *b[1:]] for b in (bars if full else bars[-16:])]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pair")
    parser.add_argument("timeframe")
    parser.add_argument("--resolve", action="store_true", help="Print normalized symbol and MCP request inputs")
    parser.add_argument("--full", action="store_true", help="Include every closed candle")
    args = parser.parse_args()
    market = resolve(args.pair, args.timeframe)
    if args.resolve:
        return {**market, **requests(market)}
    if sys.stdin.isatty():
        raise ValueError("Supply OpenMarket points JSON on stdin or use --resolve")
    data = json.load(sys.stdin)
    now = time.time()
    frames, flow = openmarket(market, data, now)
    return {**market, "source": "OpenMarket", "as_of": iso(now), "closed_flow": flow,
            "frames": {tf: summarize(bars, tf, now, args.full, context_only=tf == market["context_interval"])
                       for tf, bars in frames.items()}}


if __name__ == "__main__":
    try:
        print(json.dumps(main(), allow_nan=False))
    except (ValueError, AttributeError, KeyError, TypeError, IndexError, OSError, StopIteration, OverflowError) as exc:
        sys.exit(f"DATA BLOCKED: {str(exc) or 'unsupported market metadata'}")
