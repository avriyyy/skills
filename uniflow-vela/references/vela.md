# Operating hosted Vela

Check the live tool schemas. Names below omit the host's namespace. Supply required arguments such as a short, generic third-person `context` without personal details. Calls may consume Quant usage. Batch related drawings, reuse reads and avoid polling.

## Establish the connection

- Find `vela_read_chart`, `vela_set_chart`, `chart_peek`, `vela_mark_up_chart` and `vela_draw_on_chart` under LuxAlgo. Discover optional indicator and cleanup tools when needed. A listed tool alone does not prove access.
- If missing, link the [official LuxAlgo MCP setup](https://www.luxalgo.com/mcp/) and ask the user to connect through the host. If authorization expired, use the existing connection's sign-in flow. Never collect tokens or alter client settings.
- Call `vela_read_chart` first. For a hidden or sleeping tab, ask the user to keep [Vela](https://vela.luxalgo.com/chart) open and visible. Retry a transient read once after the tab responds. If still unavailable, report the exact blocker. Do not spend repeated calls on an absent chart.
- Read the returned status, layout, active slot, symbol, timeframe, chart type, clock, viewport and existing indicator IDs. Read the actual tool result even if the transport reports success. `vela_read_chart` does not provide OHLCV.
- `chart_open` and `chart_command` target a separate in-chat preview. They do not provide historical bars or the hosted position tool. Never change a requested Binance perpetual into a spot or Hyperliquid preview.

## Frame the chart

Use the requested pane or the active pane. Slot numbers start at zero. For an ambiguous layout ask which pane to use. Change only required fields via `vela_set_chart`. For slot 0, add the required context to this example fragment.

```json
{"charts":[{"slot":0,"symbol":"BINANCE:BTCUSDT.P","timeframe":"15m","chart_type":"candles"}]}
```

Check the result for the exact ticker including suffix, exchange, interval and standard candles. For a read-only request leave the pane untouched. Never shrink the layout, repurpose a neighboring pane or remove user work. Use UTC ISO timestamps with an explicit offset for drawings. Use `visible_range.from` and `to` together if necessary. Aim for 60-120 readable candles, the decisive swing and right-side room. Prefer one uncluttered pane with the regular price scale. Avoid changing the user's scale unless needed for legibility.

Take the baseline via `chart_peek` with `chart_index` equal to the selected slot. Check the actual image and metadata. Read localized decimal separators correctly. If the baseline is unavailable after one retry, stop before markup. Keep the baseline for comparison. The final annotated capture is the deliverable.

If any write returns queued or times out, stop dependent writes. Recheck the pane and image once visible. Do not replay pending changes blindly. If the member switches charts during analysis, verify the destination again before resuming.

## Select evidence

- Use `vela_mark_up_chart` for candle-derived findings. Specify `slot` and a small `concepts` list. Start with one or two relevant findings, e.g. `[{"concept":"market_structure","strength":2,"count":2},{"concept":"support_resistance","count":2}]`. Inspect returned state, time and price. Discard stale, invalidated or already filled levels.
- Alternatives include `liquidity` for a sweep, `order_blocks` with `breakers:false` for a fresh base, `fair_value_gaps` with `include_mitigated:false`, `key_levels` for prior-day extremes or `dealing_range` for a confirmed leg. Avoid stacking several versions of the same idea.
- Each markup call changes the chart. Same-concept replacement may erase prior assistant markup. Set `replace:false` when ownership is uncertain. Track groups returned during this run. Reuse visible evidence instead of layering duplicates. Use `explain` only for a requested walkthrough so bubbles do not mask the screenshot.
- Use the [indicator workflow](#indicators) when it resolves a specific uncertainty. Keep the price pane clear. Do not claim unseen numeric indicator values.

## Indicators

The bundled Uniflow Structure overlay is optional. The local candle helper computes the default events without saving anything. If it is already on the chart, verify the inputs. When a saved copy is requested, search `quant_search_user_scripts` by exact name and type indicator. Reuse a verified copy. Never overwrite a same-name script on name alone.

For a requested new installation, validate the bundled source with `quant_validate_pine_script`. Resolve errors before saving. Use `quant_save_script` with the validated code, no existing script ID and `add_to_chart:false`. Give the user the returned `chart_url`. Attach via `vela_add_indicator` with the returned `script_id` and chosen `slot`. Confirm rendering. A linter pass alone cannot establish performance or runtime compatibility.

For a library study use `library_search` with `type:"indicators"`, check the exact study via `library_get_indicator`, then use `vela_add_indicator` with its returned `library_slug`. Supply one ID or slug, never both. Read setting names with `vela_get_indicator_settings` before changing settings on a study added for this run. Use `vela_set_indicator_settings` with its ID and only the required name/value pairs. Respect plan limits. Skip unavailable studies without silently replacing the analysis.

## Draw the scenario

1. Recheck slot, symbol and timeframe. Use `vela_draw_on_chart` with `slot`, `context`, and the checked `title` and `drawings` from the plan helper. Send only supported fields. Use levels grounded in the evidence permitted by the live tool, including exact returned Vela markup prices. Never invent anchors or pass prices the tool does not allow. If the tool limits sources, reconcile values with its returned markup before drawing.
2. Use one `position` with one entry point, `stop`, `target` at TP1 and `end_time`. Stop and target orientation determine long or short. Tone is cosmetic. Use the conservative entry edge and a light `zone` for the full range. TP2 gets one dashed `level`. The visual width is separate from the expiry. If future coordinates are clipped, adjust the visible range or shorten the box. Never move a price to fit the image.
3. Keep at most two context annotations beyond the plan. A `zone` uses two opposite time/price corners. For `fib`, use chronological impulse endpoints at their actual times. Use `demand` and `supply` tones for support and resistance. Use a short `note` or labels for missing values. Keep text off wicks, price labels and the current candle. Never illustrate a hypothetical path as observed candles.
4. For WAIT, keep one or two evidenced watch levels and a short condition. Remove only newly created clutter via `vela_remove_drawings` with explicit `groups` and `slot`, or `vela_remove_indicators` with the exact added IDs. Never use bulk removal. Preserve the final requested markup.
5. Capture the final `chart_peek`. Inspect the actual picture for the right pane, fresh candles, entry range, readable SL and TP, direction, RR and unobscured price scale. Cross-check the prices against the plan. Fix only the affected group and recapture once if necessary. If verification fails, flag the mismatch and avoid sending a misleading diagram. See [delivery](output.md).
