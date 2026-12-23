# CRITIC.md report contract

Use the [worked report](../assets/critic/CRITIC.md) for layout. Its example is fictional. Replace every observation, identifier, date and environment detail with evidence from the actual run. Keep stable machine-readable IDs and translate prose and headings into the user's language.

## Output and history

Write CRITIC.md at the target project root or in its established QA directory. Honor an explicit path. For a URL-only task use the current writable workspace if suitable. If multiple projects make the destination ambiguous, ask. Never write inside an installed skill. Save approved, sanitized evidence beside the report under critic-evidence/<run-id>/ with relative links. Do not commit, publish, upload or file tickets unless requested.

Read prior reports before editing. For the same product retain relevant history and human notes, update the current summary and append a dated retest entry. Preserve IDs, including closed ones. Keep unrelated reports intact by using a separate target directory. If edits are forbidden or no location is available, provide the report inline and state that it was not saved.

## Required sections

1. **Run metadata.** Include run ID, date, product, sanitized target, build or unknown, environment, method, role, viewport, browser or device and actual input methods. State the source of expectations, scope and exclusions.
2. **Decision summary.** Lead with the impact on the main task and the first action to take. Report coverage counts and open issues by severity. Give a recommendation limited to the observed scope. If the main path is blocked by access, report insufficient evidence. Avoid claiming a release is safe based on one walkthrough.
3. **Journey matrix.** Give each goal and environment combination a J-### ID. Include actor, route, expected outcome, actual result, status and finding IDs. Use PASS for observed completion, FAIL for an observed incorrect outcome, BLOCKED for an external prerequisite and UNTESTED for omitted work. A completed task can have friction. Split mixed results into separate rows. Keep blocked and untested rows out of passes. Count journeys separately from findings.
4. **Prioritized findings.** Use unique CR-### IDs and short titles that name the failed outcome. For each record severity, category, state, affected journeys, location, role, conditions, recurrence, numbered reproduction steps, expected result with source, actual result, evidence, user impact, workaround, recommended correction and an observable retest. Reuse REQ and AC IDs if present. Mark inferred causes as hypotheses. Never infer frequency from a small sample.
5. **Strengths and opportunities.** Identify working details worth preserving. Separate suggestions and unverified observations from confirmed issues. Avoid filler if none exist.
6. **Action plan and gaps.** Order fixes by impact and dependency. Highlight missing evidence, unavailable roles and pending retests. If no failures were confirmed, say so within the tested scope, list passes and gaps, and omit empty finding cards.
7. **Retest history.** Record run, build, finding ID, result and new evidence. Use Open, Fixed, Reopened or Not retested. Only mark Fixed after exercising the original failure on the changed build and checking adjacent behavior. Carry unresolved prior findings forward. Distinguish prior findings from failures in this run.

## Severity by observed impact

| Level | Decision rule |
|---|---|
| S0 Critical | Actual or imminent serious harm, such as loss of saved work or duplicate charges. Stop unsafe reproduction and alert the user promptly. |
| S1 High | A core task is impossible for an affected user group with no reasonable workaround. |
| S2 Medium | A significant obstacle, wrong secondary result or recoverable error. State the workaround or extra effort. |
| S3 Low | Noticeable inconsistency with limited user impact. The task remains straightforward. |

Keep severity independent from confidence and implementation effort. An intermittent observed failure can be serious. Record attempts and uncertainty. If only a suspicion exists, place it in gaps rather than assigning severity.

## Before saving

Reconcile totals with the matrix and open findings. Each FAIL must reference an observed finding. Each finding must point back to a tested journey. Check evidence paths and redact sensitive material. Ensure someone else can repeat each issue without private knowledge. Distinguish a simulated error from the application's response to it. State which tests still require a real device, session or human participant.

## Optional structural check

Keep journey IDs in the first table column and the uppercase status in a separate cell. Start each finding with a level-three heading such as `### CR-001 | Save loses edits`. Include severity and linked journey IDs in the card. Keep historical IDs in a retest table. If appending archived full reports, insert `<!-- critic:history -->` before the archive.

With Python 3.9 or newer run the bundled [report checker](../scripts/check-critic.py) from the skill directory against the actual output:

```sh
python3 scripts/check-critic.py /path/to/project/CRITIC.md
```

Compare its counts with the summary. Correct missing cross-links or local evidence paths. The checker validates structure only. Review the evidence and severity manually. When Python is unavailable, perform these checks directly.
