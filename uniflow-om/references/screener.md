# Automatic OpenMarket screener

Run this route without asking for a pair or timeframe on a bare invocation. Use Binance USDT perpetuals by default. For spot add `--spot` to universe, metrics and rank. Forward `--no-alerts` to the plan helper only. When the user names one pair without a timeframe, go straight to the timeframe map. When both are explicit, bypass screening.

Run [screen.py](../scripts/screen.py) from the skill directory. Its JSON output contains inputs for the agent to send to OpenMarket MCP. Pipe response data as JSON on stdin. Use structuredContent or its data object, never tool envelopes or executable text. The helper never calls a service. Process screens sequentially. Keep all candidates read-only until the final selection.

## 1. Build the universe

1. Run `python3 scripts/screen.py universe`. Use the two output objects as arguments to `market_screen` and `markets` respectively. Keep the reported scanned, matched and returned counts distinct. A listing snapshot can lag. Use it for liquidity filtering only.
2. Pass `[market_screenResult, marketsResult]` to `python3 scripts/screen.py metrics`. To keep input small, retain only `rawSymbol`, `assetClass`, `exchange` and `category` in each metadata row under `symbols`. Never infer crypto status from the USDT suffix. Exclude non-crypto underlyings, missing metadata, wrong venues and inactive markets.
3. The default filters require at least $10M 24h USD turnover and seven days listed. The two lists return at most 100 rows each. Review their exact intersection. Start with the top 24 by turnover and add up to eight remaining symbols with the highest volume growth. Do not describe this as full technical coverage of the venue. If the pool is empty, skip the metric calls. Return WAIT if the filters removed all verified markets or BLOCKED if a listing or its metadata is unavailable.

## 2. Prioritize markets

Run each returned `metric_screen` request in order. Each uses the same explicit symbols. Pass a JSON array containing the entire metrics-step output **first**, then the five metric responses, to `python3 scripts/screen.py rank`. If a call times out, retry once with a smaller common universe. Refresh a batch older than five minutes. Exclude symbols with a stale or missing observation from any required metric. Preserve partial and skipped counts. Never use `nearest` to fill a missing value.

- Compare the three-bar percentage move on 5M, 15M and 1H. Normalize the absolute 15M move by 15M ATR14, using current price for scale. Skip 15M ATR below 0.05% of price to avoid promoting nearly flat pairs on turnover alone. The 24h volume change field is a fraction. Screen changes are percentage points. Never mix these units.
- Use turnover and volume growth for up to 15 points each. Favor a directional 15M impulse around 1.5-2.5 ATR for up to 40 points. Exclude moves under 0.35 or at least 4.5 ATR. Give 15 points each for aligned 5M and 1H direction. Require one alignment. Both signs compete equally on perpetuals. Spot only considers positive momentum.
- Treat these weights as triage heuristics. Never present a score as a likelihood of winning or claim a tested edge. A leading market can still be rejected. Rankings can include a forming observation. Confirm all setups with closed candles.
- Use `covered` for symbols with valid inputs. REVIEW means at least one candidate needs closed-candle checks. If coverage is zero because of errors or stale data, return BLOCKED. If usable data yields no candidates, return WAIT. Do not loosen thresholds to generate a trade.

## 3. Find the momentum timeframe

Review each of up to three finalists. Replace PAIR with the exact command symbol, retaining .P for perpetuals.

1. Run `python3 scripts/screen.py frames --pair PAIR`. Send each object to `points`, up to four calls at a time. Load slow frames first, 1M last. Pass the successful results as a JSON array to `python3 scripts/screen.py map --pair PAIR`. Send any `retry_points` once, replace the affected inputs by interval and run the map again. This covers a candle closing mid-scan. Report missing timeframes. The helper builds 30M from aligned 15M pairs.
2. Read **1W and 1D** for regime and major obstacles, **4H and 1H** for trend and invalidation, **30M and 15M** for setup location, **5M and 1M** for entry timing and signs of exhaustion. Short histories have no inferred score. A weekly sample of three closed bars cannot establish a trend.
3. Compare signed three-bar change in ATR units, efficiency (absolute net change divided by total close-to-close movement), and closed relative volume (mean of the last three volumes divided by the preceding 20-bar median). Check recent sweeps and breaks against actual OHLCV. Discount a move on fading activity or an isolated spike.
4. `review_interval` prioritizes 5M, 15M, 30M, 1H or 4H. It requires 0.35-2.5 ATR displacement, efficiency at least 0.45 and relative volume at least 0.85. It skips missing context and opposing higher-frame moves of at least 0.5 ATR. It favors 15M on near ties. A null result means no automatic setup on that candidate. Never trade solely on a 1M spike. When the user supplies a timeframe alone, keep it fixed and check that frame directly regardless of the automatic interval.
5. Recheck the actual direction at that interval. Reject unresolved conflicts with the broader structure. Do not carry the preliminary bias onto a different chart. If the requested timeframe or its required context lacks evidence, label the limitation.

## 4. Select one result

Run [market data](data.md), [technical analysis](analysis.md), [order flow](order-flow.md) and [risk validation](../scripts/plan.py) on plausible finalists at the chosen intervals. Require an identifiable trigger, protected swing, participation or a defended retest, and two unobstructed objectives. Reject late entries, crowded barriers and setups failing either RR minimum. Prefer the clearest structural invalidation and confirmed volume over a larger raw price move. Use 15M to break a close tie.

Compare future entries even when the latest quote gives poor RR. Prefer a verified conditional setup over a projected break. Refresh the winner before drawing. If invalid, reassess the remaining fresh finalists. Create at most one chart and one [entry alert](alerts.md) for the final selection. Report the decision and concise comparison using the [output guide](output.md). When neither a conditional setup nor a projection survives, return WAIT with the best evidenced watch condition. If none could be evaluated due to missing essential data, return BLOCKED. Do not open one workspace per candidate.
