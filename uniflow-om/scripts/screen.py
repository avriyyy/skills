"""Prepare OpenMarket screen requests and rank candidates locally. No writes or orders."""
import argparse
import json
import math
import re
import statistics
import sys
import time

sys.dont_write_bytecode = True
import market

# Scan both directions with the same windows. The deeper pass uses closed candles.
METRICS = (("delta_pct", "5m"), ("delta_pct", "15m"), ("delta_pct", "1h"),
           ("atr", "15m"), ("price", "15m"))
WINDOWS = {"1m": "64m", "5m": "6h", "15m": "32h", "1h": "72h",
           "4h": "12d", "1d": "64d", "1w": "364d"}
MIN_VOLUME = 10_000_000
MIN_ATR_PCT = 0.05  # Avoid ranking tiny moves on near-flat, high-turnover pairs.


def venue(spot):
    return ("BINANCE", "SPOT") if spot else ("BINANCE_FUTURES", "PERPETUAL")


def universe(spot):
    exchange, category = venue(spot)
    return {
        "market_screen": {"exchange": exchange, "category": category, "limit": 100,
                          "sort": {"field": "volume24hUsd", "direction": "desc"},
                          "where": [{"field": "volume24hUsd", "op": "gte", "value": MIN_VOLUME},
                                    {"field": "volumeChange24h", "op": "gte", "value": -1},
                                    {"field": "ageDays", "op": "gte", "value": 7}]},
        "markets": {"exchanges": [exchange], "categories": [category], "symbolFilter": "USDT",
                    "sortField": "VOLUME_24H", "sortDirection": "SORT_DIRECTION_DESC", "pageSize": 100}}


def finite(x):
    return type(x) in (int, float) and math.isfinite(x)


def shortlist(listing, metadata, spot):
    exchange, category = venue(spot)
    if listing["scope"].split()[:2] != [exchange, category]:
        raise ValueError("Unexpected listing exchange or category")
    allowed = {s["rawSymbol"] for s in metadata["symbols"]
               if s["exchange"] == exchange and s["category"] == category
               and s["assetClass"] == "ASSET_CLASS_CRYPTO"
               and re.fullmatch(r"[A-Z0-9]+USDT", s["rawSymbol"])}
    pool = {}
    for row in listing["rows"]:
        r = dict(zip(listing["columns"], row))
        symbol = r["rawSymbol"]
        vol, growth, age = r["volume24hUsd"], r["volumeChange24h"], r["ageDays"]
        if (symbol in allowed and all(map(finite, (vol, growth, age, r["lastPrice"])))
                and vol >= MIN_VOLUME and growth >= -1 and age >= 7 and r["lastPrice"] > 0):
            pool[symbol] = {"usd": vol, "growth": growth}
    liquid = sorted(pool, key=lambda s: (-pool[s]["usd"], s))[:24]
    active = sorted(set(pool) - set(liquid), key=lambda s: (-pool[s]["growth"], s))[:8]
    symbols = liquid + active
    calls = []
    if symbols:
        for name, tf in METRICS:
            req = {"metric": name, "interval": tf, "quote": "USD", "limit": len(symbols),
                   "universe": {"kind": "symbols", "exchange": exchange, "symbols": symbols}}
            if name == "delta_pct":
                req["params"] = {"bars": 3}
            elif name == "atr":
                req["params"] = {"period": 14}
            calls.append(req)
    return {"exchange": exchange, "scanned": listing["scanned"], "matched": listing["matched"],
            "returned": len(listing["rows"]),
            "eligible": len(pool), "pool": {s: pool[s] for s in symbols}, "metric_screen": calls}


def rank(batch, screens, spot, now):
    exchange, _ = venue(spot)
    if batch["exchange"] != exchange:
        raise ValueError("Venue changed during screen")
    pool, values, partial = batch["pool"], {}, {}
    for screen in screens:
        sel = screen["selector"]
        tf = next(k for k, v in market.OM_INTERVAL.items() if v == sel["interval"])
        key = (screen["metric"], tf)
        if (key not in METRICS or key in values or sel["exchange"] != exchange or sel["quote"] != "USD"
                or screen["unit"] != ("percent_points" if key[0] == "delta_pct" else "price")):
            raise ValueError("Unexpected metric, duplicate screen or wrong exchange")
        elapsed = now - market.epoch(screen["asOf"])
        if not -5 <= elapsed <= 300:
            raise ValueError("Refresh expired screen batch")
        valid = values[key] = {}
        for row in screen["rows"]:
            symbol, age = row["symbol"], row.get("data_age_seconds")
            if symbol not in pool or symbol in valid:
                raise ValueError("Unexpected or duplicate symbol in metric screen")
            if (row.get("ok") and finite(row.get("value")) and finite(age)
                    and 0 <= age <= market.seconds(tf) - max(0, elapsed)):
                valid[symbol] = row["value"]
        if screen["scanned"]["partial"] or screen.get("skipped") or len(valid) < len(pool):
            partial["/".join(key)] = {"usable": len(valid), "skipped": len(screen.get("skipped", []))}
    if set(values) != set(METRICS):
        raise ValueError("Incomplete metric batch")
    ranked = []
    covered = 0
    for symbol, info in pool.items():
        if any(symbol not in values[key] for key in METRICS):
            continue
        fast, base, slow, atr, price = (values[key][symbol] for key in METRICS)
        if atr < 0 or price <= 0:
            continue
        covered += 1
        if 100 * atr / price < MIN_ATR_PCT or base == 0 or (spot and base < 0):
            continue
        direction = 1 if base > 0 else -1
        move = abs(base) * price / (100 * atr)
        # Favor participation, directional persistence and room for a retest.
        aligned = int(fast * direction > 0) + int(slow * direction > 0)
        if move < 0.35 or not aligned:
            continue
        liquidity = 15 * min(1, max(0, math.log10(info["usd"] / MIN_VOLUME) / 2))
        activity = 15 * min(1, max(0, info["growth"]))
        impulse = 40 * min(1, move / 1.5) * max(0, 1 - max(0, move - 2.5) / 2)
        if not impulse:
            continue
        ranked.append({"pair": symbol + ("" if spot else ".P"), "bias": "up" if direction > 0 else "down",
                       "priority": round(liquidity + activity + impulse + 15 * aligned, 2),
                       "volume24h_usd": info["usd"], "volume_change_pct": round(100 * info["growth"], 2),
                       "move_atr": round(move, 2), "change_pct_3bars": {"5m": fast, "15m": base, "1h": slow}})
    ranked.sort(key=lambda r: (-r["priority"], -r["volume24h_usd"], r["pair"]))
    status = "REVIEW" if ranked else ("WAIT" if covered else "BLOCKED")
    return {"as_of": market.iso(now), "status": status, "scanned": batch["scanned"], "matched": batch["matched"],
            "returned": batch["returned"], "eligible": batch["eligible"],
            "requested": len(pool), "covered": covered, "partial": partial,
            "qualified_for_review": len(ranked), "candidates": ranked[:3]}


def frame_requests(pair):
    m = market.resolve(pair, "15m")
    return [{"rawSymbol": m["rawSymbol"], "exchanges": [m["exchange"]], "type": "TRADE_SIDE_AGNOSTIC_AGG",
             "interval": tf, "lookback": lookback, "detail": "full", "gapfill": False}
            for tf, lookback in reversed(WINDOWS.items())]


def momentum(summary):
    rows = summary["closed_utc_ohlcv"]
    atr = summary.get("atr14")
    result = {"closed": len(rows)}
    if rows:
        result["range_low_high"] = [min(r[3] for r in rows), max(r[2] for r in rows)]
    if not atr:
        return {**result, "status": "limited history" if len(rows) < 28 else "flat"}
    closes = [r[4] for r in rows[-4:]]
    net = closes[-1] - closes[0]
    path = sum(abs(b - a) for a, b in zip(closes, closes[1:]))
    baseline = statistics.median(r[5] for r in rows[-23:-3])
    recent = statistics.mean(r[5] for r in rows[-3:])
    return {**result, "closed_through_exclusive": summary["closed_through_exclusive"],
            "move_atr": round(net / atr, 3),
            "efficiency": round(abs(net) / path, 3) if path else 0,
            "relative_volume": round(recent / baseline, 3) if baseline else None,
            "events": [e for e in summary["structure_last40"] if e[0] >= rows[-3][0]]}


def timing(frames, spot):
    """Prioritize an execution chart for review, never infer an entry or a fill."""
    choices = []
    for tf in ("15m", "5m", "30m", "1h", "4h"):
        f = frames.get(tf, {})
        move, volume = f.get("move_atr", 0), f.get("relative_volume")
        if not 0.35 <= abs(move) <= 2.5 or not volume or (spot and move < 0):
            continue
        if volume < 0.85 or f["efficiency"] < 0.45:
            continue
        higher = frames.get(market.CONTEXT[tf], {}).get("move_atr")
        if higher is None or (move * higher < 0 and abs(higher) >= 0.5):
            continue
        strength = (min(volume, 2) / 2 + f["efficiency"] + min(abs(move), 1.5) / 1.5
                    + (0.25 if move * higher > 0 else 0))
        choices.append((strength, tf))
    if not choices:
        return None
    best, tf = max(choices, key=lambda x: x[0])
    if any(name == "15m" and best - score <= 0.15 for score, name in choices):
        return "15m"
    return tf


def frame_map(pair, responses, now):
    m = market.resolve(pair, "15m")
    source = {}
    for result in responses:
        item, = result["series"]
        tf = next(k for k, v in market.OM_INTERVAL.items() if item["id"]["interval"] == v)
        if tf not in WINDOWS or tf in source:
            raise ValueError("Unexpected or duplicate timeframe")
        source[tf] = result
    frames, missing = {}, {}
    for tf in market.CONTEXT:
        request = source.get("15m" if tf == "30m" else tf)
        if not request:
            missing[tf] = "not returned"
            continue
        try:
            bars, _ = market.openmarket(market.resolve(pair, tf), request, now)
            summary = market.summarize(bars[tf], tf, now, full=True, context_only=True)
            frames[tf] = momentum(summary)
        except ValueError as exc:
            missing[tf] = str(exc)
    # One fresh 15M request also repairs a stale derived half hour.
    retry = [req for req in frame_requests(pair) if req["interval"] in missing]
    ready = "move_atr" in frames.get("15m", {})
    preferred = timing(frames, m["category"] == "SPOT") if ready else None
    return {"pair": m["pair"], "as_of": market.iso(now), "frames": frames,
            "missing": missing, "retry_points": retry, "review_interval": preferred}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", choices=["universe", "metrics", "rank", "frames", "map"])
    parser.add_argument("--spot", action="store_true")
    parser.add_argument("--pair")
    args = parser.parse_args()
    if args.step in ("frames", "map") and not args.pair:
        parser.error("Supply --pair with the exact pair including .P for perpetuals")
    if args.step == "universe":
        return universe(args.spot)
    if args.step == "frames":
        return frame_requests(args.pair)
    inputs = [item.get("data", item) for item in json.load(sys.stdin)]
    if args.step == "metrics":
        listing, metadata = inputs
        return shortlist(listing, metadata, args.spot)
    if args.step == "rank":
        return rank(inputs[0], inputs[1:], args.spot, time.time())
    return frame_map(args.pair, inputs, time.time())


if __name__ == "__main__":
    try:
        print(json.dumps(main(), allow_nan=False))
    except (ValueError, KeyError, IndexError, TypeError, AttributeError, StopIteration, OverflowError) as exc:
        sys.exit(f"SCREEN BLOCKED: {str(exc) or 'unexpected screen response'}")
