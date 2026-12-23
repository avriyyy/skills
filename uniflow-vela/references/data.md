# Candle and price evidence

Use Python 3.9+ from the skill directory. The helpers require only the standard library. Pass validated tokens as separate arguments. Never interpolate free-form chat into shell commands. The resolver and plan checker work offline.

## Resolve and fetch

```sh
python3 scripts/market.py BTCUSDT.P 15M --resolve
python3 scripts/market.py BTCUSDT.P 15M
python3 scripts/market.py ETHUSDT 4H --full
```

- The resolver checks syntax only. Use the returned `symbol` and `vela_timeframe` in Vela. On the data feed keep the exchange and category, strip only the final `.P` from the raw symbol. Never infer a contract from a similar last price.
- Supported inputs are 1M, 3M, 5M, 15M, 30M, 1H, 2H, 4H, 6H, 8H, 12H, 1D, 3D and 1W. Monthly contracts and monthly candles are outside this command. Ask for a supported interval if necessary. A weekly request uses broader weekly history.
- The default calls public Binance spot market data or USD-M perpetual market data. It checks listing status, price increment, candle duration, sequence and server time. No account, key, order endpoint or third-party proxy is needed. Stop on invalid listings. Respect regional, permission and rate limits. Never disable TLS verification.
- Fetch up to 240 closed trade candles per frame plus the current candle. Read UTC bar opens. `closed_through_exclusive` is the open of the current bar. `live_ohlcv` is open, high, low, **latest trade reference**, volume. Never present a trade price as mark price, bid, ask or guaranteed execution.
- The default result summarizes the entire window and displays the last 16 closed bars. Use `--full` when a proposed anchor or intervening retest needs older bars. Recent pivots require two completed bars on both sides. `structure_last40` lists UTC open, event and tested boundary. ATR uses Wilder smoothing over 14 true ranges. Volume compares the last closed bar with the preceding 20-bar median.
- Check the latest candle time and price against the Vela image and returned levels. Allow for elapsed trades. If the discrepancy changes the trigger, invalidation or RR, refresh once and reconcile before proceeding. Never silently mix charts or dates.

## Same-instrument fallback

When REST is unavailable and the host already provides an authorized OpenMarket data connection, use **only** read-only market tools. Vela remains the chart. Do not provision another service or switch exchanges. Query `markets` for the exact active contract if needed. `points` with `detail:"full"` provides rows and a last trade time. This example requests 5M perpetual candles.

```json
{"exchanges":["BINANCE_FUTURES"],"rawSymbol":"BTCUSDT","type":"TRADE_SIDE_AGNOSTIC_AGG","interval":"5m","lookback":"18h","gapfill":false,"detail":"full"}
```

Use `BINANCE` and category SPOT for spot. For the second call use the resolver's context interval and a suitable duration, e.g. `1h` and `120h`. Pass the two unmodified `structuredContent` objects (or the corresponding JSON objects containing `series`) as a JSON array on stdin to `python3 scripts/market.py BTCUSDT.P 5M --openmarket`. Do not include tool envelopes or credentials. When the host cannot pipe data, calculate directly from verified rows with the same checks. Never manually invent missing bars. A provider may truncate history or reject an interval. Never label a different interval as the requested one.

For either data path require the correct venue, category and pair, complete consecutive UTC OHLCV, a current candle, and a fresh last trade. Use at least 28 closed candles per numeric frame, enough for the prior 20-bar range and eight subsequent event checks. Prefer 100 or more. For `limited_history:true` or a provider history clamp, state the actual coverage and verify the swing sequence on a wider Vela view before qualifying the setup. Do not infer trend from a single pivot.

If the context series is too short, pass just the execution series to the helper. Inspect the wider frame on the same Vela slot with `vela_set_chart` and `chart_peek`, then restore and verify the requested interval before drawing. Label this as visual context. If the execution series is missing, stale or too short, report a limited chart review without a plan or alerts.

Avoid borrowing a price increment from spot for a perpetual. Where `tick` is unavailable, use exact confirmed traded or Vela levels only and disclose the missing tick check.

## Before delivery

Refresh the live reference before publishing and before alert creation. A newly closed bar requires reassessment. Inspect intervening highs and lows for a prior stop, target or expired trigger. Recompute after meaningful changes. If current data or enough history remains unavailable, return BLOCKED with the affected source and the smallest recovery action. Never fill gaps with the model's memory.

[Binance spot market data](https://developers.binance.com/docs/binance-spot-api-docs/faqs/market_data_only) · [USD-M candles](https://developers.binance.com/docs/derivatives/usds-margined-futures/market-data/rest-api/Kline-Candlestick-Data) · [USD-M contract rules](https://developers.binance.com/docs/derivatives/usds-margined-futures/market-data/rest-api/Exchange-Information)
