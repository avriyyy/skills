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

Read `chart_drawing_list` before layering drawings. Use `chart_drawing_schema` for exact tool names, roles, text and style keys. Use the same checked [plan.py](../scripts/plan.py) result for the chart and written plan. Call `chart_drawing_add` once per object in `drawings`. Record each returned drawing ID. Each anchor has a role, epoch time in **milliseconds** and numeric price.

| Purpose | Tool and anchors |
| --- | --- |
| Position | Use `LongPosition` for a long or `ShortPosition` for a short. Anchor `entry` at the validated worst fill, the high edge for long or low edge for short. Set `stop` to SL and `target` to TP2. Use green for reward and red for risk. Keep compact native stats. |
| Entry zone | A translucent `Rectangle` spans the exact low and high prices across the position window. Omit it for a single-price entry. |
| First partial | One dashed `HorizontalRay` at the helper's exact 1R price, labeled TP1, 1R and 50% of original size. A projected breakout carries a projection tag on this line. |
| Context | `FibonacciRetracement` with chronological `from` and `to` on a confirmed impulse, or `TrendLine` with `start` and `end` through confirmed pivots. |

Start at the setup candle's UTC open. End the position and rectangle at `review_by`. OpenMarket requires at least two bars of visual width. For a one-bar window only, use a two-bar drawing and keep the original deadline. The width shows the review window and makes no prediction about when price will reach a target.

Keep the chart free of floating text, notes, callouts, summary cards and legends. Use only short labels attached to levels. Put prices, trigger, expiry, analysis and partial RR in chat. Use at most two optional context drawings. For WAIT, mark one or two observed levels without a position. Do not substitute auto-generated swings, the live quote, manual alert prices or a different setup's anchors.

## Verify and deliver

1. Refresh state. Verify workspace, venue, pair, interval and pane. Compare each saved drawing ID, tool and every time-price pair with the checked output. OpenMarket may reorder anchors. Verify SL < entry < TP1 < TP2 for long, or SL > entry > TP1 > TP2 for short. Using exact price units, check that the saved TP1 ray and SL are equally distant from the position entry on opposite sides. The native RR spans entry to TP2. Report the 50/50 blended RR separately. If any anchor differs, correct this run's object and verify again before notifying. Check for intervening trades that invalidate the scenario.
2. Render the final `chart_screenshot`. Inspect the PNG for visible candles, correct pane, readable prices and enough space around labels. If clipped, adjust the view or use `chart_drawing_update` on this run's IDs only. Remove only this run's accidental duplicates. Never clear the chart.
3. Budget one baseline, one final render and one correction. Respect the three renders per 30 seconds limit and any `retryAfterMs`. Wait for a pending render instead of duplicating calls. If the final image remains unverifiable, give a partial report and skip alert writes.
4. Return the exact working link when supplied. Mention scratch expiry from the result. A screenshot remains useful after a temporary chart expires. Do not claim a chart was saved permanently.
