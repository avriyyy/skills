# Planning documents

Use the [worked PRD](../assets/planning/PRD.md) as a structural example. Replace its domain, diagrams and identifiers with the actual project. Follow existing repository conventions and the user's language. Keep the summary short and the implementation detail precise.

## Choose one primary document

| Intent | Default output | Emphasis |
|---|---|---|
| New product, MVP or substantial redesign | PRD.md | Problem, audience, outcomes, requirements, UX and release |
| Single feature in an existing product | SPEC.md | Parent requirements, behavior delta, constraints, contracts and regression cases |
| Technical proposal with alternatives | RFC.md | Context, options, tradeoffs, recommendation, migration and rollback |

Honor an explicit filename or format. Inspect the current project and its documentation first. Update the matching document in place, preserving human edits and stable IDs. If a root file covers another initiative, use docs/<initiative>/PRD.md or the repository's equivalent. In a multi-project workspace, resolve the target before writing. Never write project output into the installed skill. Link supporting files by relative path. Avoid creating redundant documents.

Write after the interview resolves the important decisions. Do not generate a blank file on bare invocation. If the user requests an early draft, label unknowns and blockers. For chat-only, read-only or unwritable contexts deliver complete Markdown inline and state whether a file was saved. Planning authorizes documentation only. Do not provision accounts, deploy or start coding based on a plan.

## Authoring checklist

1. **Identity and summary.** Use YAML front matter with a stable document ID, kind, status, revision, language and actual update date. Use draft, in-review, approved or superseded. Only mark approved with explicit evidence. Explain the problem, target users, current workaround, value and first release. Cite relevant evidence. Separate facts from proposals.
2. **Goals and boundaries.** Define measurable outcomes, measurement method, time window, baseline and target when known. Identify non-goals and deferred work. Never invent numbers, owners, market evidence or commitments.
3. **Actors and journeys.** Specify roles, permissions, entry conditions, primary journey, alternate paths, empty states, validation, interruption and recovery. Include visual decisions, mobile behavior and accessibility when relevant.
4. **Requirements.** Give each observable behavior a stable REQ-### ID, priority, rationale or source, dependencies and linked acceptance IDs. Use one obligation per row. Define business invariants, units, defaults, time zones and edge cases. Distinguish required outcomes from implementation proposals.
5. **Diagrams.** Include a fenced Mermaid flowchart with a meaningful failure or alternate branch and a short textual explanation. Add erDiagram for related entities, sequenceDiagram for service boundaries or stateDiagram-v2 for lifecycle rules when useful. Use simple node IDs, quoted labels and matching domain names. Do not invent a backend for a static page.
6. **Schemas and interfaces.** Define a data or content schema, including types, required fields, nullability, constraints, ownership and relationships. For a content site describe sections, assets and actions. For structured payloads include a valid example and a rejected case. Use [JSON Schema 2020-12](https://json-schema.org/draft/2020-12) where useful. For existing APIs link their authoritative schema and describe authentication, inputs, outputs, errors, idempotency and side effects. Never include secrets or real personal data.
7. **Quality and delivery.** Specify applicable accessibility, performance, privacy, retention, security and observability outcomes with verification methods. Record dependencies, rollout, migration, rollback and support risks in proportion to the change.
8. **Verification and handoff.** Map every required behavior to AC-### Given/When/Then examples and a test level. Cover failure, permissions and retries where relevant. Identify the smallest ordered implementation slices, prerequisites, completion criteria and blocked items. Use stable IDs in AEL and tests where applicable. Record assumptions, decisions with rationale, remaining questions and revision changes.

## Review before delivery

- Check unique IDs, valid cross-references and at least one observable acceptance case per requirement. Preserve retired IDs. Keep the same names across diagrams, schema and tests.
- Check relative links, parse JSON and YAML, and use an available [Mermaid parser](https://mermaid.js.org/syntax/flowchart.html) and schema validator. Verify positive and negative examples. Report unavailable checks as unverified.
- Make unknowns explicit with their impact. Do not treat a draft, an unresolved dependency or a hypothetical test as an approved or verified result.
- Report paths, revision, key decisions, unresolved blockers and validation results. Reuse the document in later sessions rather than repeating the interview.
