"""Resolve a Vela request and summarize public Binance trade candles. No account access."""
import argparse
from datetime import datetime, timezone
import json
import math
import re
import statistics
import sys
import time
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, build_opener

# Each pair maps an execution interval to the larger frame used for context.
CONTEXT = {"1m": "15m", "3m": "15m", "5m": "1h", "15m": "1h", "30m": "4h",
           "1h": "4h", "2h": "1d", "4h": "1d", "6h": "1d", "8h": "1d",
           "12h": "1d", "1d": "1w", "3d": "1w", "1w": None}
OM_INTERVAL = {"1m": "MINUTE", "5m": "FIVE_MINUTES", "15m": "FIFTEEN_MINUTES",
               "30m": "THIRTY_MINUTES", "1h": "HOUR", "4h": "FOUR_HOURS",
               "1d": "DAY", "1w": "WEEK"}


def resolve(pair, frame):
    match = re.fullmatch(r"(?:BINANCE:)?([A-Z0-9]{2,30})(\.P)?", pair.upper(), re.ASCII)
    tf = frame.lower()
    if not match or tf not in CONTEXT:
        raise ValueError("Use a Binance pair with optional .P and one of " + ", ".join(CONTEXT))
    raw, suffix = match.groups()
    return {"symbol": "BINANCE:" + raw + (suffix or ""), "rawSymbol": raw,
            "exchange": "BINANCE_FUTURES" if suffix else "BINANCE",
            "category": "PERPETUAL" if suffix else "SPOT", "interval": tf,
            "vela_timeframe": tf.upper() if tf[-1] in "dw" else tf,
            "context_interval": CONTEXT[tf]}


def seconds(tf):
    return int(tf[:-1]) * {"m": 60, "h": 3600, "d": 86400, "w": 604800}[tf[-1]]


def aligned(ts, tf):
    # Weekly bars begin Monday. Binance chooses the phase of its three-day bars.
    offset = 345600 if tf == "1w" else 0
    return (ts - offset) % (86400 if tf == "3d" else seconds(tf)) == 0


def iso(ts):
    return datetime.fromtimestamp(ts, timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def epoch(value):
    ts = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if ts.tzinfo is None:
        raise ValueError("Expected timestamp with UTC offset")
    return ts.timestamp()


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        raise ValueError("Unexpected redirect from market data service")


def public(path, **params):
    url = path + ("?" + urlencode(params) if params else "")
    with build_opener(NoRedirect).open(url, timeout=10) as response:
        return json.loads(response.read(16_000_000))


def binance(market):
    perp = market["category"] == "PERPETUAL"
    root = "https://fapi.binance.com/fapi/v1/" if perp else "https://data-api.binance.vision/api/v3/"
    raw = market["rawSymbol"]
    info = public(root + "exchangeInfo", **({} if perp else {"symbol": raw}))
    matches = [s for s in info["symbols"] if s["symbol"] == raw and s["status"] == "TRADING"
               and (s.get("contractType") == "PERPETUAL" if perp else s.get("isSpotTradingAllowed"))]
    if len(matches) != 1:
        raise ValueError("Exact active Binance listing not verified")
    tick = next(f["tickSize"] for f in matches[0]["filters"] if f["filterType"] == "PRICE_FILTER")
    if not math.isfinite(float(tick)) or float(tick) <= 0:
        raise ValueError("Invalid price increment")
    frames = {}
    for tf in (market["context_interval"], market["interval"]):
        if not tf:
            continue
        rows = public(root + "klines", symbol=raw, interval=tf, limit=241)
        if any(r[6] + 1 - r[0] != seconds(tf) * 1000 for r in rows):
            raise ValueError("Kline duration mismatch")
        frames[tf] = [[r[0] / 1000, *r[1:6]] for r in rows]
    server = public(root + "time")["serverTime"] / 1000
    if abs(time.time() - server) > 30:
        raise ValueError("Server and local clocks disagree")
    return frames, tick, server


def openmarket(market, data, now):
    """Read unmodified structuredContent objects supplied by an existing MCP connection."""
    frames = {}
    for result in data if isinstance(data, list) else [data]:
        series, = result.get("data", result)["series"]
        identity = series["id"]
        if any(identity[k] != market[k] for k in ("exchange", "category", "rawSymbol")):
            raise ValueError("Wrong venue, market type or pair")
        if identity["type"] != "TRADE_SIDE_AGNOSTIC_AGG":
            raise ValueError("Expected trade candles")
        tf = next(k for k, v in OM_INTERVAL.items() if identity["interval"] == v)
        if tf in frames or tf not in (market["interval"], market["context_interval"]):
            raise ValueError("Unexpected or duplicate timeframe")
        trade = epoch(series["summary"]["last_trade_at"])
        if not -5 <= now - trade <= 90:
            raise ValueError("Stale or future last trade")
        indices = [series["columns"].index(k) for k in ("t", "open", "high", "low", "close", "volume")]
        bars = [[row[i] for i in indices] for row in series["rows"]]
        frames[tf] = [[epoch(t), *values] for t, *values in bars]
        if not bars or not frames[tf][-1][0] <= trade < frames[tf][-1][0] + seconds(tf):
            raise ValueError("Last trade does not belong to latest bar")
    return frames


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


def summarize(rows, tf, now, full=False):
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
    if len(bars) < 29 or not (bars[-1][0] <= now < bars[-1][0] + step):
        raise ValueError("Need at least 28 closed bars and a current candle for " + tf)
    live = bars.pop()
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
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--resolve", action="store_true", help="Only normalize syntax. No network.")
    mode.add_argument("--openmarket", action="store_true", help="Read points result(s) as JSON on stdin instead of REST")
    parser.add_argument("--full", action="store_true", help="Include every closed candle")
    args = parser.parse_args()
    market = resolve(args.pair, args.timeframe)
    if args.resolve:
        return market
    if args.openmarket:
        data = json.load(sys.stdin)
        now = time.time()
        frames, tick, source = openmarket(market, data, now), None, "OpenMarket"
    else:
        frames, tick, now = binance(market)
        source = "Binance"
    if market["interval"] not in frames:
        raise ValueError("Missing requested interval")
    return {**market, "source": source, "as_of": iso(now), "tick": tick,
            "frames": {tf: summarize(bars, tf, now, args.full) for tf, bars in frames.items()}}


if __name__ == "__main__":
    try:
        print(json.dumps(main(), allow_nan=False))
    except (ValueError, KeyError, TypeError, IndexError, OSError, StopIteration, OverflowError) as exc:
        sys.exit(f"DATA BLOCKED: {str(exc) or 'unsupported market metadata'}")
