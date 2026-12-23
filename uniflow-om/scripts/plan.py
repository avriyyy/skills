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


def first_target(entry, stop):
    """Mirror the stop across the reference entry for an exact gross 1R partial."""
    return price(2 * price(entry) - price(stop))


def entry_bound(side, sl, tp2, bps, step):
    """Worst possible entry satisfying the TP2 floor with this fixed stop and exit."""
    long = side == "long"
    factor = 1 + (bps if long else -bps) / 10000
    limit = (tp2 + 2 * sl) / (3 * factor)
    rounding = ROUND_DOWN if long else ROUND_UP
    if step is not None:
        return (limit / step).to_integral_value(rounding=rounding) * step
    return limit.quantize(Decimal(1).scaleb(limit.adjusted() - 11), rounding=rounding).normalize()


def check(market, side, low, high, sl, tp1, last, tp2, tick=None, cost_bps=None, project_break=None):
    if side not in ("long", "short") or (side == "short" and market["category"] != "PERPETUAL"):
        raise ValueError("Spot supports long or wait only")
    low, high, sl, last, tp2 = map(price, (low, high, sl, last, tp2))
    long = side == "long"
    entry = high if long else low
    expected = first_target(entry, sl)
    if tp1 is not None and price(tp1) != expected:
        raise ValueError(f"TP1 must be exactly 1R at {expected:f}. Omit TP1 to calculate it automatically")
    tp1 = expected
    targets = [tp1, tp2]
    trigger = price(project_break) if project_break is not None else None
    step = price(tick) if tick is not None else None
    if step and any(p is not None and p % step for p in (low, high, sl, *targets, trigger)):
        raise ValueError("Off-tick level. Recheck evidence and recalculate")
    # The 2R requirement below also puts TP2 beyond the calculated 1R partial.
    ordered = sl < low <= high < tp2 if long else tp2 < low <= high < sl
    if not ordered:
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
    if cost >= risk:
        raise ValueError("Modeled costs consume the entire 1R partial")
    if abs(tp2 - entry) - cost < 2 * (risk + cost):
        bound = entry_bound(side, sl, tp2, bps, step)
        edge = "high <=" if long else "low >="
        raise ValueError(f"TP2 fails 1:2 at the worst fill. With this stop and TP2, {edge} {bound:f}. "
                         "Check a structural retest zone. The bound alone is not a setup")
    blended = sum(abs(p - entry) for p in targets) / 2
    return {"entry": entry, "low": low, "high": high, "stop": sl, "last": last,
            "project_break": trigger,
            "targets": targets, "risk_per_unit": risk, "cost_per_unit": cost if cost_bps is not None else None,
            "gross_rr": [rr(abs(p - entry), risk) for p in targets],
            "gross_rr_both_50_50": rr(blended, risk),
            "adjusted_rr_both_50_50": rr(blended - cost, risk + cost) if cost_bps is not None else None,
            "adjusted_rr": [rr(abs(p - entry) - cost, risk + cost) for p in targets] if cost_bps is not None else None}


def alerts(plan, market, side, expires_at=None):
    """Propose at most one notification as price crosses into the entry zone."""
    if plan.get("project_break") is not None:
        return []
    if plan["last"] > plan["high"]:
        level, condition = plan["high"], "cross_down"
    elif plan["last"] < plan["low"]:
        level, condition = plan["low"], "cross_up"
    else:
        return []
    request = {"name": f"UF {market['pair']} {market['interval']} {side.upper()} Entry {level:f}",
               "exchange": market["exchange"], "symbol": market["rawSymbol"], "value": float(level),
               "source": "price", "interval": "1m", "condition": condition, "repeat": "once"}
    if expires_at is not None:
        request["expires_at"] = expires_at
    return [request]


def diagram(plan, market, side, anchor, now, valid_bars):
    step = seconds(market["interval"])
    if not anchor <= now < anchor + step or not aligned(anchor, market["interval"]):
        raise ValueError("Refresh snapshot. Use current bar open in UTC")
    tp1, tp2 = plan["targets"]
    if tp1 != first_target(plan["entry"], plan["stop"]):
        raise ValueError("TP1 drawing must be exactly 1R from entry")
    if side != ("long" if tp2 > plan["entry"] else "short"):
        raise ValueError("Position direction does not match the checked setup")
    # OpenMarket requires a minimum two-bar span. Do not extend the actual deadline.
    start, end = int(anchor * 1000), int((anchor + step * max(2, valid_bars)) * 1000)

    def point(role, t, p):
        return {"role": role, "time": t, "price": float(p)}

    drawings = [{"tool": "LongPosition" if side == "long" else "ShortPosition",
                 "anchors": [point("entry", start, plan["entry"]),
                             point("target", end, tp2),
                             point("stop", end, plan["stop"])],
                 "style": {"positionStats": ["target", "stop", "riskReward"], "compactStats": True,
                           "profitColor": "#00B58B", "stopColor": "#E4505C"}}]
    if plan["low"] != plan["high"]:
        drawings.append({"tool": "Rectangle",
                         "anchors": [point("from", start, plan["low"]), point("to", end, plan["high"])],
                         "style": {"color": "#679BFF18", "borderColor": "#679BFF99", "lineWidth": 1}})
    label = "Projected TP1" if plan.get("project_break") is not None else "TP1"
    drawings.append({"tool": "HorizontalRay", "anchors": [point("point", start, tp1)],
                     "text": f"{label} 1R  50%  {tp1:f}",
                     "style": {"lineWidth": 1, "lineStyle": "dashed", "textPosition": "right",
                               "textVerticalPosition": "bottom" if side == "long" else "top",
                               "color": "#159C83", "fontColor": "#159C83", "fontSize": 12}})
    return {"exchange": market["exchange"], "symbol": market["rawSymbol"], "interval": market["interval"],
            "review_by": iso(anchor + valid_bars * step), "drawings": drawings}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ("pair", "timeframe", "side", "low", "high", "sl"):
        parser.add_argument(field)
    parser.add_argument("tp1", nargs="?", help="Optional legacy check. Must equal the calculated 1R price")
    parser.add_argument("--last", required=True, help="Latest trade reference")
    parser.add_argument("--tp2", required=True)
    parser.add_argument("--tick")
    parser.add_argument("--cost-bps", help="Total round-trip allowance in basis points of entry")
    parser.add_argument("--project-break", help="Unconfirmed breakout level inside a future retest zone. No alerts")
    parser.add_argument("--no-alerts", action="store_true", help="Skip the entry alert request")
    parser.add_argument("--anchor", required=True, help="closed_through_exclusive from market.py")
    parser.add_argument("--valid-bars", type=int, default=3, help="Review horizon including current bar")
    args = parser.parse_args()
    if args.valid_bars < 1 or args.valid_bars > 999:
        raise ValueError("Invalid review horizon")
    market = resolve(args.pair, args.timeframe)
    plan = check(market, args.side, args.low, args.high, args.sl, args.tp1,
                 args.last, args.tp2, args.tick, args.cost_bps, args.project_break)
    chart = diagram(plan, market, args.side, epoch(args.anchor), time.time(), args.valid_bars)
    return {**plan, **chart,
            "entry_in_zone_now": plan["low"] <= plan["last"] <= plan["high"],
            "alert_requests": [] if args.no_alerts else alerts(plan, market, args.side, chart["review_by"])}


if __name__ == "__main__":
    try:
        print(json.dumps(main(), default=lambda d: format(d, "f"), allow_nan=False))
    except (ValueError, InvalidOperation, OverflowError, OSError) as exc:
        sys.exit(f"CANDIDATE REJECTED: {exc}")
