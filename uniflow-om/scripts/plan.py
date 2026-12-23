"""Check a proposed setup and return OpenMarket drawing and alert arguments. Never sends a request."""
import argparse
from decimal import Decimal, InvalidOperation, ROUND_DOWN, ROUND_UP
import json
import sys
import time

sys.dont_write_bytecode = True
from market import aligned, epoch, iso, resolve, seconds


def price(value):
    x = Decimal(str(value))
    if not x.is_finite() or not Decimal("1e-18") <= x < Decimal("1e15") or len(x.as_tuple().digits) > 16:
        raise ValueError("Expected positive, finite market prices")
    if Decimal(str(float(x))) != x:
        raise ValueError("Drawing would lose price precision")
    return x


def rr(reward, risk):
    return "1:" + str((reward / risk).quantize(Decimal("0.01"), rounding=ROUND_DOWN))


def entry_bound(side, sl, targets, bps, step):
    """Worst possible entry satisfying both RR floors with these fixed exits."""
    long = side == "long"
    factor = 1 + (bps if long else -bps) / 10000
    bounds = [(target + n * sl) / ((n + 1) * factor) for n, target in enumerate(targets, 1)]
    limit = min(bounds) if long else max(bounds)
    rounding = ROUND_DOWN if long else ROUND_UP
    if step is not None:
        return (limit / step).to_integral_value(rounding=rounding) * step
    return limit.quantize(Decimal(1).scaleb(limit.adjusted() - 11), rounding=rounding).normalize()


def check(market, side, low, high, sl, tp1, last, tp2, tick=None, cost_bps=None, project_break=None):
    if side not in ("long", "short") or (side == "short" and market["category"] != "PERPETUAL"):
        raise ValueError("Spot supports long or wait only")
    low, high, sl, tp1, last = map(price, (low, high, sl, tp1, last))
    targets = [tp1, price(tp2)]
    trigger = price(project_break) if project_break is not None else None
    step = price(tick) if tick is not None else None
    if step and any(p is not None and p % step for p in (low, high, sl, *targets, trigger)):
        raise ValueError("Off-tick level. Recheck evidence and recalculate")
    long = side == "long"
    entry = high if long else low
    ordered = sl < low <= high < tp1 if long else tp1 < low <= high < sl
    if not ordered or (targets[1] - tp1) * (1 if long else -1) <= 0:
        raise ValueError("Invalid stop, zone or target order")
    if trigger is not None:
        # Only a new, unconfirmed breakout followed by a retest of that level.
        if not low <= trigger <= high or (last >= low if long else last <= high):
            raise ValueError("Projected break must be ahead of price and inside the future retest zone")
    elif not min(sl, tp1) < last < max(sl, tp1):
        raise ValueError("Price already at or past invalidation or first target")
    bps = Decimal(str(cost_bps)) if cost_bps is not None else Decimal(0)
    if not bps.is_finite() or not 0 <= bps < 10000:
        raise ValueError("Invalid total cost in basis points")
    cost = entry * bps / 10000
    risk = abs(entry - sl)
    for required, target in enumerate(targets, 1):
        if abs(target - entry) - cost < required * (risk + cost):
            bound = entry_bound(side, sl, targets, bps, step)
            edge = "high <=" if long else "low >="
            raise ValueError(f"TP{required} fails 1:{required} at the worst fill. With these exits, {edge} {bound:f}. "
                             "Check a structural retest zone. The bound alone is not a setup")
    blended = sum(abs(p - entry) for p in targets) / 2
    return {"entry": entry, "low": low, "high": high, "stop": sl, "last": last,
            "project_break": trigger,
            "targets": targets, "risk_per_unit": risk, "cost_per_unit": cost if cost_bps is not None else None,
            "gross_rr": [rr(abs(p - entry), risk) for p in targets],
            "gross_rr_both_50_50": rr(blended, risk),
            "adjusted_rr_both_50_50": rr(blended - cost, risk + cost) if cost_bps is not None else None,
            "adjusted_rr": [rr(abs(p - entry) - cost, risk + cost) for p in targets] if cost_bps is not None else None}


def alerts(plan, market, side):
    """Propose independent one-time price crossings. This function has no side effects."""
    if plan.get("project_break") is not None:
        return []
    last = plan["last"]
    items = []
    if last > plan["high"]:
        items.append(("Entry", plan["high"]))
    elif last < plan["low"]:
        items.append(("Entry", plan["low"]))
    items.extend([("SL", plan["stop"]), ("TP1 50%", plan["targets"][0]), ("TP2 50%", plan["targets"][1])])
    return [{"name": f"UF {market['pair']} {market['interval']} {side.upper()} {name} {level:f}",
             "exchange": market["exchange"], "symbol": market["rawSymbol"], "value": float(level),
             "condition": "cross_up" if last < level else "cross_down", "repeat": "once"}
            for name, level in items]


def diagram(plan, market, side, anchor, now, valid_bars):
    step = seconds(market["interval"])
    if not anchor <= now < anchor + step or not aligned(anchor, market["interval"]):
        raise ValueError("Refresh snapshot. Use current bar open in UTC")
    start, end = int(anchor * 1000), int((anchor + step * 12) * 1000)

    def point(role, t, p):
        return {"role": role, "time": t, "price": float(p)}

    drawings = [{"tool": "LongPosition" if side == "long" else "ShortPosition",
                 "anchors": [point("entry", start, plan["entry"]),
                             point("target", end, plan["targets"][0]),
                             point("stop", end, plan["stop"])],
                 "style": {"positionStats": ["target", "stop", "riskReward"], "compactStats": True}}]
    if plan["low"] != plan["high"]:
        drawings.append({"tool": "Rectangle",
                         "anchors": [point("from", start, plan["low"]), point("to", end, plan["high"])],
                         "style": {"color": "#679BFF18", "borderColor": "#679BFF99", "lineWidth": 1}})
    tp2 = plan["targets"][1]
    drawings.append({"tool": "HorizontalRay", "anchors": [point("point", start, tp2)],
                     "text": f"TP2 50%  {tp2:f}  {plan['gross_rr'][1]}",
                     "style": {"lineWidth": 1, "lineStyle": "dashed", "textPosition": "right"}})
    return {"exchange": market["exchange"], "symbol": market["rawSymbol"], "interval": market["interval"],
            "review_by": iso(anchor + valid_bars * step), "drawings": drawings}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ("pair", "timeframe", "side", "low", "high", "sl", "tp1"):
        parser.add_argument(field)
    parser.add_argument("--last", required=True, help="Latest trade reference")
    parser.add_argument("--tp2", required=True)
    parser.add_argument("--tick")
    parser.add_argument("--cost-bps", help="Total round-trip allowance in basis points of entry")
    parser.add_argument("--project-break", help="Unconfirmed breakout level inside a future retest zone. No alerts")
    parser.add_argument("--anchor", required=True, help="closed_through_exclusive from market.py")
    parser.add_argument("--valid-bars", type=int, default=3, help="Review horizon including current bar")
    args = parser.parse_args()
    if args.valid_bars < 1 or args.valid_bars > 999:
        raise ValueError("Invalid review horizon")
    market = resolve(args.pair, args.timeframe)
    plan = check(market, args.side, args.low, args.high, args.sl, args.tp1,
                 args.last, args.tp2, args.tick, args.cost_bps, args.project_break)
    return {**plan, **diagram(plan, market, args.side, epoch(args.anchor), time.time(), args.valid_bars),
            "entry_in_zone_now": plan["low"] <= plan["last"] <= plan["high"],
            "alert_requests": alerts(plan, market, args.side)}


if __name__ == "__main__":
    try:
        print(json.dumps(main(), default=lambda d: format(d, "f"), allow_nan=False))
    except (ValueError, InvalidOperation, OverflowError, OSError) as exc:
        sys.exit(f"CANDIDATE REJECTED: {exc}")
