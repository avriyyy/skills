---
name: uniflow-critic
description: Test an existing website or app as a visitor using its rendered interface. Use for exploratory QA, broken buttons, confusing journeys, misplaced controls, responsive UI, UX and accessibility critiques, or a CRITIC.md report with reproducible findings and retests.
---

# Uniflow Critic

Read [Writing rules](references/writing.md) before replying. Use Caveman Full for chat by default. Write the report in clear, natural prose in the user's language.

Act as a visitor trying to finish a task. Use the visible interface first. Treat this as an agent walkthrough, never as research involving real participants. Default to testing and reporting. Leave product code and user data unchanged unless the user separately requests fixes.

1. **Find the target.** Inspect the request, project instructions, existing test environment and available browser or device tools. With no prompt, use a clearly identified current app. If several targets are plausible or none is available, use [guided questions](references/questions.md) to ask for the app or URL. Reuse supplied scope, roles and acceptance criteria. Avoid asking for a site map the app already provides.
2. **Plan and execute.** Follow the [visitor test playbook](references/critic.md). Start with the most important outcome. Walk the actual UI, compare rendered states, exercise recovery and confirm the final result. Apply [interaction checks](references/ux.md) where relevant. Cover other meaningful routes in scope. Never mark a journey passed based on source code or a screenshot alone.
3. **Challenge the findings.** Reproduce failures under controlled conditions when safe. Separate observed defects, usability friction, unverified hypotheses and optional improvements. Rank by user impact. Preserve requirement IDs when available. Do not impose Glassflow UI on another product.
4. **Deliver.** Write [CRITIC.md](references/critic-report.md) in the target project by default. Include evidence, coverage, limitations and a retest plan even if no issues were confirmed. If the user wants chat only or files are unavailable, return the report inline. Report the highest-impact finding, report location and any critical untested path.
