# Vela price alerts

A live Uniflow Vela invocation includes one-time price notifications. Run this step automatically for a validated, current LONG or SHORT after checking the annotated picture. Respect host permissions, explicit opt-outs, `--no-alerts` and read-only requests. Skip alert writes for research, dry runs, examples, WAIT, BLOCKED, expired plans, uncertain market identity or failed visual verification. A plain discussion of a pair does not request an account change.

## Build the alert set

Refresh the exact same instrument. Check intervening price action and rerun the plan helper with the latest price. Reassess if a new candle closed or the trigger, zone, stop or targets changed. Never arm an old plan after invalidation.

Use `alert_requests` from [plan.py](../scripts/plan.py). Preserve the full `binance:PAIR.P` or `binance:PAIR` even when the REST query used the bare pair. Never substitute spot when the alert service cannot confirm a perpetual. Send levels as decimal strings. Use `frequency:"once"` for intrabar crossings. Keep the analysis timeframe in the name. No in-chat chart ID, bar-close rule or custom indicator alert is required.

| Event | Price condition | Meaning |
| --- | --- | --- |
| Entry from above | `cross_down` at the high edge | First boundary on a pullback |
| Entry from below | `cross_up` at the low edge | First boundary on a recovery |
| Already inside or exactly on an edge | No new entry alert | Report in zone now, check trigger |
| Long SL / short SL | `cross_down` / `cross_up` | Structural risk level |
| Long TP1 and TP2 | `cross_up` at each target | 50% of original size at each |
| Short TP1 and TP2 | `cross_down` at each target | 50% of original size at each |

The nearest edge depends on the current price, even for a breakout. A crossing may skip the zone in a gap. A wick touching a level exactly may not cross it. A notification does not verify the trigger, a trade, a stop execution or a partial exit.

## Apply once and verify

1. Check for `alerts_list` and `alerts_create_price`. If unavailable, deliver the plan and list the unarmed levels. Read `alerts_list` with `type:"price"`. Inspect only relevant records, active quota and delivery details. Do not expose unrelated account data.
2. Match on venue, exact instrument including suffix, numeric level, condition, frequency and active status. Reuse equivalent active alerts. A paused, suspended, errored or fired alert is not active. Do not rearm a previously fired event for the same setup. Avoid overwriting a manual pause. Leave unrelated and earlier alerts unchanged.
3. Preflight remaining capacity. If insufficient for all missing levels, report the gap before creating a partial set. Never delete or pause other alerts to make space.
4. Create only missing alerts, one at a time with `alerts_create_price`. Pass one request object and the required generic context. Verify the resolved venue, instrument, direction, price, frequency, ID and notification channel after each result. If the service misroutes an alert, pause only the wrong alert just created using its returned ID, verify and stop. Never retry a write after an ambiguous response without first checking the list.
5. On denial, service error or quota change, stop further writes. Reconcile with `alerts_list` and report exactly what is active, already triggered, missing or undeliverable. Use `alerts_history` scoped to the relevant ID if a trigger must be checked. Never claim delivery based on an ID alone. Do not switch notification channels or silently install another service.
6. Report the actual status for entry, SL, TP1 and TP2, including reused alerts and the reported channel. Include the returned Vela chart link for this instrument. Keep IDs for follow-up when available.

Price alerts are independent. SL or TP can fire before entry. One alert does not cancel another. The review deadline does not expire server alerts. Tell the user to review remaining alerts when the plan expires or becomes invalid. If asked to stop them, confirm the matching IDs and use `alerts_pause` on that set only. Never claim ongoing supervision.
