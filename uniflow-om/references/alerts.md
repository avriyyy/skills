# OpenMarket entry alert

Create at most one price alert per verified setup. The only event is price crossing into the entry zone. Never create alerts for SL, TP1 or TP2, including after an entry notification. Keep exit levels in the plan and chart.

## Eligibility

- Require a live invocation, a valid conditional LONG or SHORT, fresh data, both RR checks and a verified chart. In a screen, only the selected final plan qualifies.
- Skip all writes for `--no-alerts`, projections awaiting a break, dry runs, read-only requests, WAIT, BLOCKED, expired or invalidated setups and unverified charts. Pass `--no-alerts` to [plan.py](../scripts/plan.py) when disabled.
- Discover `alert_list` and `alert_create`. Check `chart_status.access` for **Alerts and watchlists** (`mcp:alerts`). If missing or refused, explain what is unavailable and how to reconnect with that option. Keep the chart and written plan. Never request trading access or credentials.

## Boundary and expiry

| Latest trade price | Action |
| --- | --- |
| Above the entry zone | One `cross_down` at the upper edge |
| Below the entry zone | One `cross_up` at the lower edge |
| Inside the zone, including either edge | Report that price is already in the zone. Send no alert request. |

These rules apply to both sides. The nearest boundary may differ from the worst-fill price used for RR. For a single-price entry, both edges are identical.

1. Refresh prices and check for invalidation or a target hit before entry. Reassess after a new close. Run the helper on the verified plan with the real last price. Keep the original expiry when rechecking the same plan.
2. Use only the returned `alert_requests`. A valid list is empty or contains one entry request using the exact exchange and raw symbol, price source, 1m evaluation, one crossing, `repeat:"once"` and `expires_at` matching the UTC entry deadline. Stop if these differ. Never fall back to an alert without an expiry.
3. Read `alert_list` before writing. Compare the market, source, interval, actual rule value, condition, repeat, expiry and state. A name can retain an old price after a manual edit. Reuse an equivalent armed alert. Do not duplicate a pending rule, override manual changes or pauses, or rearm a fired event for the same setup.
4. Create only the missing entry alert. Verify its ID, status and rule through `alert_list`. Only `armed` means active. Reconcile ambiguous responses before retrying. Report pending, refused, expired or mismatched results accurately. Pause a misrouted alert only if this run just created it and its ID is verified. Never delete an alert implicitly.
5. Report the actual crossing level, direction, expiry and verified delivery channel in one line. A price crossing does not confirm a candle close, successful retest or fill. A gap can skip the zone. Do not promise continuous monitoring or automatic cancellation on early invalidation. Leave manually edited alerts intact unless the user requests a change.
