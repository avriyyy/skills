# Glassart UI quality

Apply these checks to the actual task. Preserve explicit requests and product requirements. For a focused edit, limit changes to the affected flow. For design-only work, specify the intended behavior and flag anything that needs implementation.

## Decide what belongs

Before drawing, complete this sentence using the brief or existing product.

> The user needs to ___, so they must first see ___ and be able to ___.

Use that answer to order the screen. If the brief is incomplete, make the smallest reversible assumption. Ask for missing facts only when the answer changes the work. A brief for a form does not imply a marketing page, a theme switcher, or an onboarding tour.

Try two quick checks.

- **Remove it.** If removing a section, icon, effect, or line of copy leaves the task, brand, meaning, and readability intact, remove it.
- **Change the labels.** If a server dashboard could become a storefront by changing a few nouns, check whether the first view reflects the product's real work. Keep familiar form conventions and predictable navigation.

## Compose for the content

| Context | Lead with | Question before adding |
|---|---|---|
| Landing page | A concrete outcome, a direct next step, and actual product evidence | Does the visitor need a feature grid, process, pricing table, or FAQ to decide? |
| Portfolio | The person's name, work, and a useful contact path | Does a badge repeat the heading? Does the illustration compete with the work? |
| Dashboard | The condition that needs attention and its next action | What decision changes when someone sees this metric or chart? |
| List or table | The field that distinguishes rows and the most useful action | Is a menu necessary for a single common action? |
| Settings or form | Related fields, their consequences, and a clear save path | Do extra panels clarify grouping or merely enclose every field? |
| Component gallery | Comparable specimens, captions, and working states | Does an exception to the grid help demonstrate a wide component? |

Use a single column for sequential work, a split when users need two things together, and a grid for comparable items. Give unequal items different spans only when their content warrants it. Use the real number of steps, tiers, and links. Do not force a three-step process, a highlighted plan, a mosaic, or a multi-column footer.

Use the [spacing hierarchy](foundations.md) to express relationships. Keep label and hint close, add space between complete groups, and reserve the largest intervals for changes of subject. Vary section structure with content. Keep repeated records aligned for scanning.

## Keep the Glassart identity

- **Canvas.** Use one active Glassart accent pair with the neutral base. Sky and Lilac together form one theme. Keep the gradient continuous across the page. Do not add unrelated glow, radial orbs, background grids, or a fresh gradient per section. Separate preview blocks are appropriate in component documentation.
- **Material.** Start with a flat content plane. Place frosted glass around the main group, then elevate a menu or dialog when it opens. Count distinct blurred planes visible together. If more than two compete, flatten the least important one first. Multiple sibling cards may use the same fill without separate backdrop filters. Preserve explicit master examples.
- **Shape.** Use the original radius and shadow scales. Reserve pills for tags, badges, and genuinely round controls. Use a focus ring for focus. A stripe, dot, or badge needs an actual meaning and an accompanying label or accessible equivalent.
- **Type and imagery.** Let Patrick Hand identify headings and short actions. Keep data in Nunito Sans. Use the original SVGs when available. Add a directional arrow only when direction matters. Avoid redundant eyebrow pills, decorative emoji, unrelated line drawings, and simulated terminals or browser frames that imply nonexistent functionality.
- **Motion.** Animate the element whose state changed. Keep nearby content steady. Avoid perpetual decorative motion, staggered entrances on every row, and extra bounce layered over press feedback. A spinner can loop while real work is pending. Stop it on completion or failure. Follow the [motion recipes](motion.md) for skeleton limits and reduced motion.

## Use honest content

Write in the product's language. Name the object and action, such as “Retry import” or “Download invoice”. A label above a heading should add information. Keep field labels visible. Use placeholders only to demonstrate a format. Keep unknown values distinct from zero.

Use supplied or verified figures, customer logos, quotes, activity, and claims. Omit unsupported endorsements, rankings, status lights, and trend deltas. In prototypes, mark sample content visibly near the relevant data. Never present a simulated save, payment, or submission as a real success.

Give each chart a specific question, unit, and time range when applicable. Name the comparison period for a change. Prefer a sentence for one value. Use direct labels, line patterns or marker shapes to distinguish series in monochrome, with sufficient contrast between meaningful marks.

## Design the full interaction

Use real links for destinations and buttons for actions. Verify the result beyond the click. Remove inert affordances. When a required action is unavailable, explain why and provide a working alternative if one exists.

| State | Example for a deployment screen |
|---|---|
| First use | “No deployments yet.” Offer the actual setup action. |
| Filtered out | “No deployments match these filters.” Offer Clear filters. |
| Loading | Keep filters visible and reserve the final row geometry. Announce what is loading once. |
| Access denied | Explain the missing permission. Offer an access request only if supported. |
| Failed | Identify what failed, retain selections, and provide a safe retry. |
| Complete | Show the confirmed status and the affected deployment. Keep focus stable. |

For example, when the task is to retry a failed deployment, put the project, environment, failed step, and available recovery action together. Use one frosted work area, flat rows with dividers, and an elevated details menu if needed. Add a history chart only if historical comparison affects the decision.

## Delivery check

Check applicable items against the actual result. In an implementation task, fix failures within scope before handing off. In an audit, report findings without editing.

1. **Purpose.** The first view makes the next decision clear. Each section supports it or another explicit requirement.
2. **Visual hierarchy.** One accent family, readable ink, deliberate glass depth, correct fonts and purposeful icons. Compare with the relevant source board.
3. **Evidence.** Trace each claim or metric to data. Check sample labels, actual destinations and confirmation states.
4. **Interaction.** Exercise the main path, keyboard focus, cancel, repeat activation, failure, and recovery. Confirm the resulting state or navigation.
5. **Resilience.** Check compact and wide layouts, long text, supported themes, reduced motion, and applicable empty and loading states.
6. **Report.** Summarize what was tested with concrete evidence. Mark unverified items explicitly. For a requested checklist, use Pass, Fail, or Untested with one observation per applicable item.
