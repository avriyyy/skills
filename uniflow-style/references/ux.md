# Interaction design and recovery

Apply these rules to the flow in scope. Preserve the host's accessible primitives, platform conventions and user preferences. Use [WCAG 2.2 AA](https://www.w3.org/TR/WCAG22/) as the accessibility target. Confirm actual behavior before claiming a pass.

## Plan the experience

Start with the user's goal, entry point and observable completion. Walk the shortest path. Remove unnecessary choices, reuse previously supplied information and disclose advanced settings only when needed. Keep the primary action, its effect and any cost visible before commitment.

For each consequential action, specify the trigger, pending feedback, confirmed result, failure recovery and focus destination. Include interruption and re-entry. For a design handoff, annotate these states beside the affected component. For a small edit, cover the changed interaction and adjacent states only.

Example for saving a profile:

| Event | Visible response | Focus and recovery |
|---|---|---|
| Submit valid changes | Keep the button width stable and show “Saving…” | Preserve focus and suppress duplicate submits from Enter and click |
| Server accepts | Show the saved values and announce “Profile saved” once | Keep the current position |
| Email rejected | Show the reason beside Email | Link the error to the field and preserve other edits |
| Connection drops after sending | Show “We couldn't confirm the save” | Keep the draft, check server state and offer a safe next step |
| Another device changed the profile | Explain which fields changed | Offer a comparison before replacing either version |

## Motion by component

Use existing motion tokens first. The ranges below are fallback design defaults in milliseconds. Adjust for distance and input. Avoid stacking custom animation on top of built-in transitions.

| Component | Trigger and response | Duration |
|---|---|---|
| Button or icon button | Show press feedback immediately. Restore on release, cancellation or pointer exit. Keep the hit area fixed. | 80-120 |
| Checkbox, radio or switch | Transition the indicator with the value. Keep the label and control stationary. | 120-180 |
| Tabs or segmented control | Move the indicator to the selected item. Avoid sliding large content areas. | 140-200 |
| Dropdown, tooltip or accent ring | Reveal from the trigger. Preserve a continuous pointer path. Close without delaying input. | 100-160 |
| Accordion | Expand only the relevant region. Handle changing content height without clipping. | 160-220 |
| Dialog or drawer | Fade the backdrop and move the panel a short distance. Activate focus management immediately. | 180-260 |
| List update or toast | Highlight the affected item briefly. Preserve reading position and focus. | 120-200 |
| Route change | Keep the shell stable. Fade changed content only when it aids orientation. | 150-220 |

Prefer opacity and transform. Use ease-out for entrances and a shorter ease-in for exits. Interrupt or reverse from the current state on rapid input. Never queue repeated clicks, delay the underlying action, or depend on animation completion to unlock controls. Avoid animating every property, large blur changes, error shakes, endless decorative loops and automatic parallax.

Respect prefers-reduced-motion and any in-app reduction setting. Remove travel, scaling, shimmer, smooth scrolling and nonessential transitions. Preserve immediate state changes, visible pending text and keyboard focus. Avoid flashing. Provide pause or stop controls for applicable automatically moving content.

## Input and navigation

- Use native links, buttons and labeled fields. Give icon-only controls accessible names. Provide visible focus, logical tab order and equivalents for hover, dragging and gestures. Avoid hover-only actions. Allow dismissal without making a selection.
- Keep touch targets around 44 by 44 CSS pixels where practical. Check the WCAG 2.2 AA target size minimum of 24 by 24 CSS pixels or a valid exception. Tiny accent arcs need an equivalent accessible picker when they cannot meet target sizing. Compact styling must preserve usable hit areas.
- For menus, expose expanded state and support keyboard navigation appropriate to the control. Escape closes the topmost layer. Restore focus to its trigger when appropriate. Keep supplementary hover content dismissible, hoverable and persistent while in use.
- Follow the [modal dialog pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/). Name the dialog, move focus inside, keep background content inert, contain Tab navigation, provide a visible close control and restore focus on close. If the trigger disappeared, choose the next logical control. Avoid nested dialogs.
- Preserve filters, pagination and scroll on return. Make shareable views addressable where safe. Update the title and orient focus on full route changes. Avoid stealing focus on background updates. Keep sticky bars and virtual keyboards clear of the focused field.
- At 320 CSS pixels and 200% text zoom, verify readable reflow and reachable actions. Confine necessary two-dimensional scrolling to its component. Test long names, translations and multiline errors. Check contrast on actual glass composites in every supported mode. Target 4.5:1 for normal text and 3:1 for large text and essential control boundaries. Add text or shapes alongside color.

## Forms and feedback

Follow [WAI form notifications](https://www.w3.org/WAI/tutorials/forms/notifications/). Show persistent labels and format hints. Support autofill, paste and appropriate input keyboards. Validate when the user has enough information to correct a value, usually on blur or submit. Avoid interrupting typing. Clear stale errors as values change. Validate again on the server.

On failure, identify the field, explain the problem and give a concrete fix. Associate messages with their controls using aria-describedby and mark invalid fields. For multiple failures, focus a linked error summary. For a single invalid field, focus that field. Preserve safe entries. Avoid storing passwords, payment details or sensitive drafts in browser storage.

Keep local feedback near the action. Use a polite status region for routine results and urgent alerts sparingly. Never announce every timer tick or repeat the same message in multiple live regions. Toasts suit secondary confirmation. Keep essential instructions, errors and recovery actions available after transient feedback disappears.

## Loading, exceptions and data integrity

| Situation | Expected behavior |
|---|---|
| First load | Reserve final geometry. Use skeletons for predictable content and a labeled progress indicator for work. Hide decorative placeholders from assistive technology. Clear busy state on every terminal path. |
| Refresh or slow response | Keep usable data visible, mark stale data, and offer cancellation when supported. Show percentages only when measured. Ignore obsolete responses after a newer search or navigation. |
| Empty or filtered | Distinguish first use from zero results. Offer creation or clearing filters as appropriate. Keep unknown counts distinct from zero. |
| Offline or failed read | State what is unavailable, preserve context and provide a working retry. Label cached results. Claim queued work only if durable queuing exists. |
| Expired session or denied access | Offer sign-in and a safe return path for expired sessions. Explain missing access without exposing private data. Offer access requests only when supported. |
| Missing resource or stale link | Provide a safe parent destination or search. Avoid redirect loops. |
| Conflict or rejected optimistic edit | Reconcile with authoritative state, revert only the rejected change, preserve subsequent edits and offer review or correction. |
| Rate limit or temporary outage | Respect server retry guidance. Bound safe retries and stop when the request becomes irrelevant. Keep unrelated actions usable. |
| Unknown write outcome | Check operation status or reconcile using the same supported idempotency key. Never retry an ambiguous payment, booking or destructive write blindly. |
| Partial batch failure | Show which items succeeded and which failed. Retry failed items only. Do not repeat completed work. |
| Unexpected exception | Isolate the failed region, retain navigation and safe input, and offer a meaningful fallback. Log sanitized diagnostics. Show a safe reference ID only when available. Never expose stack traces, tokens or raw server responses. |

For irreversible actions, name the target, scope and consequences. Use an explicit action label and default focus to a safe choice. Prefer undo when genuine recovery exists. Warn before discarding unsaved edits. Do not claim cancellation reversed a server operation without confirmation.

## Verify the experience

Exercise applicable paths with real controls or isolated test fixtures. Never create destructive production failures for testing.

1. Complete the task using keyboard only, then touch. Check pointer cancellation, repeated activation, Escape, focus return and browser Back.
2. Simulate slow loading, offline, invalid input, stale responses and a rejected save. Verify that recovery works without duplicate effects or lost edits.
3. Check narrow and wide screens, zoom, reduced motion, light and dark modes, and supported accents. Inspect focus and status announcements with assistive technology where available.
4. In reviews, rank findings by user impact. Prioritize lost data, unintended actions and blocked access before cosmetic issues. Give reproduction steps, expected behavior and a concrete correction. Distinguish tested results from unverified scenarios.
