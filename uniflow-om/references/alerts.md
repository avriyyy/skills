# OpenMarket price alerts

For a live invocation automatically prepare one-time notifications after a conditional LONG or SHORT passes both RR checks and the annotated chart is verified. Price can still be outside the entry zone. A hypothetical breakout (`--project-break`) generates no alerts. Recheck the structure and rerun the standard plan on fresh data if asked after the break. Respect `--no-alerts`, explicit opt-outs and host permissions. Skip writes for examples, dry runs, read-only reviews, WAIT, BLOCKED, expired plans, unresolved instrument mismatches and failed visual verification.

## Access

Discover `alert_list` and `alert_create` in OpenMarket. Check `chart_status.access`. Alerts require the **Alerts and watchlists** add-on (`mcp:alerts`). Chart control alone does not provide that scope. If missing or `scope_insufficient`, report the pending levels and ask the user to reconnect with the add-on enabled. If the scope is present but tools are missing, report the client limitation. Never switch providers, ask for trading access, install a background process or retry without a capability change.

## Prepare and verify

1. Refresh trade data. Check for invalidation, expired trigger, a new close or an earlier target hit. Reassess and rerun [plan.py](../scripts/plan.py) with the latest reference before arming. Use its `alert_requests` individually. Check fields against the live schema. The key fields are `exchange`, raw `symbol`, numeric `value`, `condition` and `repeat:"once"`. Price is the default source. Prefer the default 1m evaluation interval for crossing alerts. The setup timeframe stays in the label. Do not claim tick-by-tick execution.
2. Use `alert_list` to match venue, symbol, price source, exact value, direction, evaluation interval, repeat and state. Reuse equivalent armed alerts. Do not duplicate pending alerts, override manual pauses or rearm a fired event for the same setup. Avoid exposing unrelated account data.
3. Check capacity if reported. Create only missing events one at a time via `alert_create`. Verify the instrument, direction, value, returned ID and status. Only `armed` counts as active. Check `creating` or `not_armed` via the list. Never retry an ambiguous write before reconciling. Stop on an unexpected market, plan limit, denial or error. Pause only a misrouted alert just created by this run via its confirmed ID if supported.
4. Report each event's true status including reused, pending, fired and missing. Use `alert_history` to check actual triggers when requested. Do not promise a delivery channel outside what the service confirms. Leave other alerts intact. Never delete an alert implicitly.

| Event | Price crossing |
| --- | --- |
| Price above entry area | `cross_down` at the upper edge |
| Price below entry area | `cross_up` at the lower edge |
| Already in the zone including either edge | Report in zone now and skip the new entry alert |
| Long SL / short SL | `cross_down` / `cross_up` |
| Long TP1 and TP2 | `cross_up` at each target |
| Short TP1 and TP2 | `cross_down` at each target |

Each TP represents 50% of the original hypothetical position. A crossing is a notification, never a fill or a confirmed close. A gap can leap across the entry zone. Alerts are independent. Stop or target can trigger before entry. The review deadline and temporary chart expiry do not cancel these alerts. Remind the user to review them on invalidation. Pause remaining IDs only if requested.
