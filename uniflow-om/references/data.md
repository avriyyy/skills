# OpenMarket data

Use Python 3.9+ from the installed skill directory. The helpers use only the standard library. The host calls OpenMarket MCP. Never pass credentials, arbitrary shell expressions or private workspace state into a helper.

## Resolve the instrument

Run `python3 scripts/market.py BTCUSDT.P 5M --resolve` with the requested pair and interval. The output separates market data requests from the optional chart action. Validate the listing with `markets` filtered by exchange, category and symbol. Its symbol filter is a substring match, so require an exact row. Use `symbol_resolve` if there is ambiguity. Never rely on a bare coin's default listing.

| Command input | Exchange | Category | Raw symbol |
| --- | --- | --- | --- |
| BTCUSDT.P | BINANCE_FUTURES | PERPETUAL | BTCUSDT |
| BTCUSDT | BINANCE | SPOT | BTCUSDT |

Use `rawSymbol` and `exchanges:[exchange]` for `points`. Use `symbol` and `exchange` for chart and alert tools. Omit the .P suffix from all wire symbols. The user-facing report keeps it. Accepted timeframes are 1M, 5M, 15M, 30M, 1H, 4H, 1D and 1W. Ask about unsupported intervals rather than silently substituting. A weekly review uses broader weekly history.

## Load and verify

1. Call `points` once per object under `candles` and `flow` from the resolver. Limit concurrency to four. The candle type is `TRADE_SIDE_AGNOSTIC_AGG`. Preserve `detail:"full"`. Keep `gapfill:false` for trade candles. Omit that field for open interest and liquidations. Check `history_note`, truncation and `last_trade_at`.
2. Pass the resulting JSON array of `structuredContent` objects or their data objects to `python3 scripts/market.py BTCUSDT.P 5M` on stdin. Substitute the user's pair and interval. The helper emits a summary and the latest 16 closed candles. Use `--full` with the same JSON for older anchors. Omit failed optional flow responses and label the limitation. If direct transfer is unavailable, use verified rows and the same arithmetic. Never transcribe a guessed candle.
3. Validate exact exchange, category, pair and interval. Require continuous UTC OHLCV, at least 28 closed bars for execution and indicator calculations, a current bar and the last trade within 90 seconds. A 30M request aggregates pairs of consecutive 15M candles from UTC half-hour boundaries. Only the final forming bar may be incomplete. Do not treat a 15M metric as a 30M reading.
4. Prefer 100+ closed candles. For `limited_history` or a provider clamp disclose coverage and check broader structure on the chart. When the helper flags `context_check_required`, it withholds indicators for that short series. Inspect higher-frame context on the scratch chart and restore the requested timeframe before markup. Label that context visual. If essential structure remains unclear, withhold the setup.
5. The live array is open, high, low, latest trade reference, volume. Use its fourth value as `--last`, never as a guaranteed fill or mark price. The execution frame's `closed_through_exclusive` is the current candle open for `--anchor`. Use a verified price increment when available. Otherwise use exact traded levels and disclose the missing tick check.
6. Refresh the execution data before drawing and before arming alerts. Reassess after a new close. If an interim high or low crossed a stop or objective, do not reuse a stale setup. Resolve discrepancies using timestamped trade data. Stop on an unresolved mismatch. Never switch venues to manufacture a result.
