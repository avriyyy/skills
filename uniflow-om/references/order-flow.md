# OpenMarket evidence guide

Use the fewest additional observations that can change the decision. State the market, interval, window and units. Choose one supporting observation and one contradiction for the report. Do not present the number of indicators as confidence.

## Closed flow first

[market.py](../scripts/market.py) compares the latest three completed execution candles with the preceding three. Both windows exclude the current candle. It matches timestamps and the exact market across separate `TRADE_AGG` BUY and SELL rows, and on perpetuals `OPEN_INTEREST_AGG` closes. Missing inputs leave a metric unavailable. Never replace missing flow with zero.

- **CVD** here is net aggressive volume in base coins over each window. Taker buy ratio is buys divided by buys plus sells. Above 0.5 means buyers led that window. These measure the same underlying trades. Count them once. A rising CVD alongside a stalled price near supply can be consistent with absorption. Require rejection before calling a reversal.
- **Open interest** uses native coin units at both endpoints to avoid a price move mechanically changing USD exposure. Compare price and OI over the same closed window. Price moving with expanding OI indicates participation. A rally with contracting OI could be short covering. A selloff with contracting OI could be deleveraging. None identifies who opened a position or guarantees continuation.
- **Divergence** requires aligned, completed windows at a tested level. For example, a fresh high with weaker buy pressure warrants checking a failed breakout. Missing confirmation means lower conviction. Never flip direction on flow alone.

## Check space to the targets

Use `metric_get` with the resolver's `profile` object. It requests POC, value area low and high over the duration of 48 execution bars. The default value area is 70%. Compare price with those levels and the nearest opposing swing. Check whether price is accepted outside value or repeatedly returns inside it. A target beyond a nearby high-volume barrier needs evidence of acceptance through that barrier. Recalculate or wait if a more realistic TP fails RR.

Distinguish rolling profiles from session and visible-range profiles. A moving viewport can change the latter. Do not imply that the rolling POC must be revisited. For an exact impulse only, consider `FixedRangeVolumeProfile` with verified start and end using its schema.

## Conditional live checks

Use `metric_get` with the resolver's `context_metrics` when a sweep, squeeze or thin book may undermine the setup. The rolling window can include a forming candle. For 30M the request uses 15M buckets over an equivalent duration. Disclose the resolution. Do not mix live readings with closed confirmation.

| Question | Check | Interpretation limit |
| --- | --- | --- |
| Was the move forced? | Perpetual long and short liquidation volume in coins. Use `points` with `LIQUIDATION_AGG` for the actual candle. SELL closes longs and BUY closes shorts. | Liquidations are sparse. A missing feed does not establish zero activity. A large print needs comparison with prior activity. |
| Is positioning crowded? | Funding in the returned unit, normally percent per eight hours. Check the market's actual funding cadence. | A normalized rate may differ from the next settlement. Do not annualize, estimate a fee or call direction from the sign alone. |
| Is liquidity fragile? | `book_imbalance` within 0.25% of mid. If necessary compare `book_depth` with side 1 for bids and -1 for asks in the same band. | A snapshot can disappear. Ignore old or isolated walls. Never place a stop solely around a displayed order. |

Check `selector`, `ok`, `unit` and `data_age_seconds` for each value. Report age when citing values. Age zero can indicate a forming bar. For this workflow skip book snapshots older than 15 seconds and price-derived metrics older than one source interval. Report stale, unsupported or plan-limited evidence as unavailable. Use the `enum` metric catalog for exact units and settings. Avoid Hyperliquid-only liquidation heat and trigger liquidity on Binance.

## Chart choices

Inspect `chart_indicator_list` with the pane index for existing studies or without it for the catalog. Check `chart_indicator_schema` before sending unknown settings. Use `chart_indicator_add` with the exact type, then refresh and inspect warnings. Use a single-venue study consistent with the requested listing. Avoid mixing an aggregated multi-venue indicator with exchange-specific candles.

- For a disputed break, consider CUMULATIVE_VOLUME_DELTA or OPEN_INTEREST below price.
- For rotation, consider SESSION_VOLUME_PROFILE or VWAP with an explicit session.
- For a narrow execution question, consider VOLUME_FOOTPRINT or ORDERBOOK_HEATMAP if permitted. Keep the final chart legible.

Use at most one extra study by default. Remove only temporary studies this run added by exact ID. Never change plan settings or switch markets to unlock a feature. Use `market_screen` and `metric_screen` for [automatic screening](screener.md) and explicit cross-market requests. A single-pair command does not need a broad scan.
