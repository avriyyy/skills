# Technical playbook

Work from evidence toward a falsifiable scenario. These are discretionary filters. Do not claim a tested edge, a win probability or guaranteed protection. Use standard trade candles. Keep the user's timeframe for execution.

## 1. Map the auction

1. On the context frame mark the latest two confirmed swing highs and lows. Higher highs plus higher lows support an uptrend. Lower highs plus lower lows support a downtrend. Otherwise classify range, compression or transition. Identify the protected swing whose loss invalidates that reading. Record timestamps and prices.
2. Locate price relative to prior day/week extremes, fresh supply or demand, repeated highs/lows and the last impulse. Use wick extremes for reach, bodies and repeated closes for acceptance. Treat support and resistance as bounded areas. Separate the first opposing barrier from a more distant target.
3. On the execution frame track the last decisive close through a confirmed swing, the quality of displacement and subsequent retest. A wick beyond a level followed by a close back inside suggests a failed auction. A break of structure needs a closed body beyond the relevant swing. A shift against the trend requires follow-through. Do not backdate a pivot to when it was unknowable.
4. Check volatility and liquidity. Compare bar ranges and stop distance with ATR14, participation with prior closed volume, and any known spread with risk. Treat thin trading, repeated gaps, large isolated spikes or an exhausted extension as reasons to wait. Perpetual funding and open interest are optional context only when independently sourced and timestamped. They do not identify who initiated the move.

## 2. Select a setup

| Setup | Required evidence | Trigger and failure |
| --- | --- | --- |
| Continuation | Directional context, impulse close beyond a key swing, orderly pullback into an unbroken origin or retest | Require rejection and close back in trend direction. Fail on loss of the protected base. |
| Failed breakout | Sweep of a prior extreme, close back inside, then opposite break of a local swing | Retest must hold the reclaimed level. Invalidate beyond the sweep. A wick alone is insufficient. |
| Range rotation | Repeated defense at both edges, no sustained acceptance outside | Reclaim an edge with room to the midpoint and opposite edge. Avoid initiating from the middle. |
| Break and retest | Compression, decisive close through a boundary, participation or follow-through | Require acceptance on retest. Cancel on return through the wrong side. Do not chase an extended candle. |

Consider both directions and name the strongest contradiction. State the most plausible sequence over a defined horizon. Separate observed structure from anticipated price action. For spot, a bearish forecast can only support a future long reclaim or WAIT.

### Find the next entry

1. Start from the market location. In a trend, identify the defended origin or retest. In a range, evaluate the next test of the stronger edge. In compression, identify which boundary is under pressure and where price could retest after a close beyond it. Prefer a reachable area given ATR and time left.
2. Build each candidate independently from observed swings, a protected invalidation and an attainable second target. Calculate the first partial from risk. Keep the actual quote in `--last`. Use a future fill inside the proposed zone. If confirmation would leave price outside the zone, specify the subsequent retest required for entry. Cancel on a missed retest, failure level, early target hit or expiry. Never assume a fill at an earlier candle.
3. Prefer a **conditional LONG or SHORT** backed by a completed structural event and independent evidence such as participation or a defended retest. Entry can still be ahead. State what must happen before entry and what would disprove the forecast. Do not double count correlated indicators.
4. If the direction and levels are defensible but the structural break is still ahead, model a **projected LONG or SHORT** using `--project-break LEVEL`. The projected break must lie within the proposed future retest zone. Require a close through that level followed by a successful retest. This is a new hypothetical sequence only. Never revive an invalidated plan. Revalidate normally after the break before issuing alerts.
5. Choose one path. Prefer stronger evidence, cleaner invalidation and accessible targets. If none survives, give the directional lean with the missing evidence and a precise condition for reassessment. Do not invent certainty, levels or a win rate.

## 3. Add only useful confluence

Use [OpenMarket order flow](order-flow.md) to test participation, absorption and room to the targets. Prefer closed evidence. Keep live snapshots separate.

- **Uniflow Structure.** The local helper tests the prior 20-bar high and low on completed OpenMarket candles. A one-sided sweep must close strictly inside. A directional close outside needs a body at least 0.6 times the preceding 14-bar simple mean true range. Ignore two-sided breaches. Mark only decisive events using native drawing anchors. The [Pine version](../assets/uniflow-structure.pine) is a portable reference for comparison. Do not upload it or treat it as an installed OpenMarket study.
- **Order block.** Identify the last opposing base before displacement that broke a confirmed swing. Bound it by actual candles, specify wick or body, count revisits and reject a close through the far edge. Avoid claiming knowledge of institutional orders.
- **Imbalance.** A bullish three-bar gap requires the third low above the first high. Reverse for bearish. Distinguish open, partly filled and invalidated. Do not assume a gap must fill.
- **Fibonacci.** Use one defensible completed impulse. Measure retracement from its end toward its origin. A 0.5 or 0.618 area matters only where separate structure agrees. Do not force targets with extensions.
- **Indicators.** Choose at most one additional study for a specific question, e.g. session VWAP for acceptance with a stated reset, or RSI divergence across aligned confirmed pivots. Keep the chart clean. Never infer exact readings from settings or a hidden panel.

## 4. Build and challenge one plan

1. Specify a bounded entry area and a trigger measurable on a named frame. Separate a price crossing from a close or retest. Do not assume a fill after a gap or an earlier touch.
2. Place SL beyond structural failure with room for actual volatility and price increments. Explain the invalidating level. Avoid arbitrary percentages, overly tight stops and moving a stop solely to pass the RR test.
3. Take **50% at exactly 1R**. Let the helper derive TP1 from the entry and SL. Nearby swings test feasibility but never set TP1. Set **TP2 for the remaining 50%** at an evidenced objective at least 2R away. If a barrier blocks the path, reassess the entry or reject that candidate. No TP3. State the condition for continuing past TP1. Do not assume the stop moves to breakeven.
4. Use the least favorable fill, the high edge for long or low edge for short. Long requires SL < low <= high < TP1 < TP2. Short reverses the order. Verify all levels against the actual chart and tick when available. Reject targets that require ignoring a nearer unbroken barrier.
5. Define cancellation before entry and an explicit UTC review deadline. By default reassess by the close of the third execution bar including the current bar. Shorten this window around a time-sensitive event. If the trigger never appears, do not chase.
6. Re-read current price. If an objective, invalidation or expiry has already passed, discard the setup and reassess. If one candle spans both stop and target, do not infer sequence from OHLC.

## 5. Check the arithmetic

Run [plan.py](../scripts/plan.py) from the skill directory. Supply the actual live reference and the current candle's UTC open from the same snapshot. Replace all placeholders. Omit optional flags when unknown.

```text
python3 scripts/plan.py PAIR TF long|short LOW HIGH SL --tp2 TP2 --last LAST --anchor OPEN_UTC [--tick TICK] [--cost-bps BPS] [--valid-bars N] [--project-break LEVEL] [--no-alerts]
```

Use the high edge for a long and the low edge for a short as entry E. Compute `R = abs(E - SL)` in price units. **TP1 = 2 * E - SL** for either side. This places TP1 one risk unit above a long entry or below a short entry. The 50% split describes size only. TP1 is halfway to TP2 only when TP2 is exactly 2R. Recompute from scratch when the entry or stop changes. Never use the live price, an alert value or a previous target as the entry reference.

Use the helper's returned `targets` for the chart and report. The optional legacy TP1 argument must match exactly. TP2 must clear 2R or equal it before rounding. An RR failure returns a limiting entry for the fixed stop and TP2. Only use an actual support or resistance zone inside that bound. Never stretch TP or shrink SL just to qualify.

If known, model total round-trip fees, slippage and relevant funding in basis points of entry. The helper subtracts cost from reward and adds it to risk. Keep the chart at exactly 1R gross for TP1 and report the lower net RR separately. Reject a candidate if costs consume TP1 or net TP2 falls below 2R. The helper truncates displayed ratios to two decimals. If costs are unknown, label the ratios gross. Never assume a guaranteed fill.

Example in synthetic units. Long 99-100, SL 98, TP1 102, TP2 104. Worst fill 100 risks 2. TP1 earns 1R, TP2 earns 2R. Taking half at each earns 1.5R **only if both fill**. TP1 followed by SL on the remainder earns 0R before costs. A positive cost allowance invalidates this exact minimum setup. Neither outcome is an expected return.

[Background on stop placement and execution risk](https://www.binance.com/en/academy/articles/what-are-stop-loss-and-take-profit-levels-and-how-to-calculate-them)
