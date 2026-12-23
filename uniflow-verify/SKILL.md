---
name: uniflow-verify
description: Specify and verify web behavior with AEL, Given/When/Then scenarios, TanStack Oracles and bounded tla-ts models. Use for acceptance testing, invariants, regression checks and verification reviews.
---

# Uniflow Verify

Read [Writing rules](references/writing.md) before replying. Default to Caveman Full in chat unless the user chose another style. Use natural prose for deliverables. Use ASCII hyphens (-) instead of em or en dashes in original writing.

Read [Specification and verification](references/verification.md). If no target is clear, ask for the behavior, feature or change to verify. Respect read-only requests and use isolated fixtures.

1. Identify the source of authority. Map each requirement ID to an observable outcome, an example and a failure boundary. Record any assumptions. Honor protected AEL contracts.
2. Reproduce the behavior through the public boundary. Compare against independent expectations. For stateful rules, exercise retries and reordered histories and include a negative control. Adapt the bundled examples to the product before claiming coverage.
3. Use bounded models for consequential transitions. State the bounds and assumptions. Retain counterexamples and turn them into regression cases when edits are in scope.
4. Report each claim as passed, failed, blocked or inapplicable with commands, evidence, limitations and the smallest reproduction. Never report an example suite as evidence about unrelated production code.
