# OpenMarket chart operations

Use the host's OpenMarket MCP namespace and current schemas. Load `skill_read` with `name:"chart-actions"` and `name:"chart-actions-tool-drawing"` for chart behavior and roles. Inspect the specific section again only when needed. Check operation status and warnings even on a successful transport.

## Connection and target

- Discover `points`, `markets`, `metric_get`, `chart_status`, chart creation, drawing and screenshot tools. If missing, point to [OpenMarket](https://openmarket.xyz/) and its Agents settings. Use the host's connector sign-in. Never ask for tokens. Check `chart_status` for current access, active workspace, role and presence.
- For a broad [screen](screener.md), also check `market_screen` and `metric_screen`. If the screener is unavailable, report the missing capability. Do not substitute a favorite pair or open a chart to start scanning. A single-pair analysis only needs the data tools for that pair.
- For the default new-chart invocation, use the `chart_create` arguments from the resolver once, after selecting one market and interval. Pass `scratch:true` without a name. The new workspace becomes active. Record its ID, link and expiry. Say it is temporary. Never name, keep, publish or delete workspaces without a separate request.
- For a named existing chart, resolve its friendly name with `chart_list` and select with `chart_workspace_select`. If the user wants an existing chart without identifying it, list and ask which one. Use `chart_show` for a named read-only inspection. Never repurpose another workspace after an error.
- Omit `workspaceId` when acting on the selected workspace. Use `chart_refresh` to check the actual pane, exchange, raw symbol, interval, plot, indicators and current state. Pass zero-based `chartIndex` when several panes exist. Check `chart_events` for concurrent edits or a user interruption when relevant. Stop on a switch, interruption or viewer-only role. Do not replay or overwrite another person's edits.
- On the chosen pane only, use `chart_symbol`, `chart_interval` or `chart_plot_type` with `plotType:"candle"` as needed. Avoid grid changes or synchronized edits to other panes. Treat `changed:false` as done. For an ambiguous write, inspect state before any retry.

## Read and frame

Use `points` for data even when nobody has a tab open. `chart_read` is optional for numeric values from a connected live tab. A missing tab for that tool is not a reason to abandon the server workflow. Do not infer exact numeric values from pixels.

Use `chart_view` only if needed to frame 60-120 candles, relevant swings and room on the right for the scenario. Use epoch milliseconds for `startTime` and `endTime`. Take one clean baseline `chart_screenshot`. Check the requested venue and candle structure. Avoid screenshots after each edit.

## Mark up the chart

Read `chart_drawing_list` before layering drawings. Use `chart_drawing_schema` for exact tool names, roles, text and style keys. Use `chart_drawing_add` once per object from the plan's `drawings` array, with pane selection if required. Each anchor is a role, epoch time in **milliseconds**, and numeric price. Span shapes need at least two bars of width. Each call returns a drawing ID. Record it immediately.

| Purpose | Tool and anchors |
| --- | --- |
| Risk and first target | `LongPosition` or `ShortPosition` with `entry` on the latest bar, `target` at TP1 and `stop` at SL on a later bar. Use compact risk/reward stats without hypothetical account size, PnL or quantity. |
| Entry or reaction zone | A translucent `Rectangle` with `from` and `to` at opposite corners. Use the time and price of the actual base for context zones. |
| TP2 or watch level | `HorizontalRay` with one `point` and short `text`. Keep the second target dashed. |
| Context | `FibonacciRetracement` with chronological `from` and `to` on a confirmed impulse, or `TrendLine` with `start` and `end` through confirmed pivots. |
| Missing price labels | A compact `Note` or `Text` with one `point` in open space. Include entry, SL and TP1 with 50% when native stats are insufficient. |

Use at most two context annotations. For a projected break, add a visible label with the direction, required close and retest. The position diagram shows hypothetical risk only. For WAIT, mark one or two observed levels and a short condition without a position. `chart_drawing_auto` is useful for exploratory swings with an explicit lookback and strength. Verify its anchors. Never let automatic swing selection replace validated position levels. Do not move prices to make the image fit.

## Verify and deliver

1. Refresh state. Match drawing IDs, tools, timestamps, directions and exact prices using `chart_drawing_list`. Confirm no market or workspace switch. Check for intervening trades that invalidate the scenario.
2. Render the final `chart_screenshot`. Inspect the PNG for visible candles, correct pane, readable prices and enough space around labels. If clipped, adjust the view or use `chart_drawing_update` on this run's IDs only. Remove only this run's accidental duplicates. Never clear the chart.
3. Budget one baseline, one final render and one correction. Respect the three renders per 30 seconds limit and any `retryAfterMs`. Wait for a pending render instead of duplicating calls. If the final image remains unverifiable, give a partial report and skip alert writes.
4. Return the exact working link when supplied. Mention scratch expiry from the result. A screenshot remains useful after a temporary chart expires. Do not claim a chart was saved permanently.
