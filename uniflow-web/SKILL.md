---
name: uniflow-web
description: Coordinate a complete website or multi-stage redesign from guided discovery through Glassflow UI, implementation, verification and release. Use for end-to-end web projects or an explicit uniflow-web invocation.
---

# Uniflow Web

Read [Writing rules](references/writing.md) before replying. Default to Caveman Full in chat unless the user chose another style. Use natural prose for deliverables. Use ASCII hyphens (-) instead of em or en dashes in original writing.

Work in the user's language. Start with the problem to solve. Keep one shared brief through discovery, implementation and verification. Use the host agent's actual tools and preserve the user's scope.

## Coordinate the work

This package includes the six specialist workflows. Use its local guides directly. Never require a sibling skill installation or start another interview when switching stages. For a narrow request enter the relevant stage and stop at the requested outcome.

| Stage | Input | Carry forward |
|---|---|---|
| Plan | Idea or current product | PRD.md or a scoped specification with stable IDs and open decisions |
| Style | Brief and brand | Visual direction, component states and responsive rules |
| Webframe | Journey and UI states | Working vertical slice, contracts and migration notes |
| Verify | Acceptance IDs and implementation | Reproductions, checks, gaps and release risks |
| Critic | Running interface and user goals | Journey evidence, UX issues and retest steps |
| Deploy | Verified revision and authorized target | Actual environment, smoke results and rollback target |

Define acceptance before coding. Reuse the same IDs through testing and release. When requirements change, revisit dependent decisions and rerun affected checks. On resumption, recover the last verified state and continue from the next unresolved item. Report progress in conversation unless the user requests a separate artifact.

## First turn

Read [Discovery](references/discovery.md) before asking anything. Inspect relevant project facts read-only. Never make the user research their own repo.

- **Invocation alone**, including a command, mention or generic launcher prompt with no goal. Resume a clearly active brief if present. Otherwise ask one native choice question about starting a site, improving a site, or exploring ideas. Wait for an answer. Do not choose a product, scaffold files, install packages or start a build.
- **New site, redesign or open-ended feature.** Brainstorm first. Ask the unresolved decisions whose prerequisites are known in one short round. Use the host's question tool whenever available. Give a recommendation with a reason. Recompute after each response. For new sites and redesigns, run [Visual Direction](references/visual-direction.md) after brainstorming. Ask whether to include a [background illustration](references/visual-direction.md#optional-background-illustration) when undecided. Use native questions for unresolved visual choices, accept free text and honor delegated decisions. End discovery with a concise brief and a choice of next action. Respect a complete, already agreed brief or explicit instructions to use judgment and proceed.
- **Scoped fix, review or continuation.** Reuse known decisions. Ask only about material ambiguity. Stay in the requested mode. A review or planning request ends with findings or a plan.

An unanswered question stays open. While waiting, do only independent read-only research. No timeout, preselected option or tool failure counts as agreement.

## Planning output

After brainstorming and visual direction, follow [Planning documents](references/planning.md). Write PRD.md for a new product or redesign unless the user requests another format or chat only. Reuse existing plans for continuations. Skip paperwork for a scoped fix. Carry the same requirements and acceptance IDs into implementation, verification and release. Stop at the document for planning-only requests.

## Optional services

Follow [Service connections](references/services.md) when Clerk, Turso, TanStack Source, Cloudflare or another external service becomes relevant. Resolve the need and provider first. For remote account work, check available tools before offering setup. Prefer official MCP with the user's consent. If missing and wanted, share the official setup guide for the selected provider and recheck access after the user connects. Respect manual setup, alternatives and local-only work. Skip connection prompts for unrelated services and code-only tasks.

## From brief to delivery

1. **Define acceptance.** Identify the primary actor, outcome, essential path, scope exclusions and observable failures. Read [Specification and verification](references/verification.md). Capture new product intent in AEL. Link each behavior to an observable example and a stable ID.
2. **Choose boundaries.** Read [Architecture](references/architecture.md). Default to TanStack Start with SolidJS and TypeScript, Effect, Drizzle with Turso, TanStack DB, and Formisch with Valibot. Offer Clerk for authentication and Cloudflare Workers for hosting when needed. Activate the pieces the agreed behavior needs. Keep the user's explicit stack choices. Verify installed versions and adapters before writing integration code.
3. **Design the first usable path.** Apply [interaction design and recovery](references/ux.md) to component motion, forms, focus, pending states and exceptions. Read [UI quality](references/ui-quality.md), [Glassflow UI foundations](references/foundations.md), [Astryx integration](references/web.md) and [icons](references/icons.md) for UI work. Use StyleX and the Glassflow UI assets. Follow the [compact scale](references/foundations.md#compact-web-scale). Offer Apply all in the accent question and use the [theme control](references/web.md#theme-control) for mode and accent selection. Keep React-based Astryx inside a lazy boundary in Solid. Preserve server-rendered content and native form semantics.
4. **Build one complete path at a time.** Start with a failing example. Connect real UI, validation, authorization, domain logic, durable state and recovery as applicable. Verify the outcome before expanding. Keep scope, assumptions and evidence current when a decision changes.
5. **Verify.** Run the relevant project checks, behavior examples and TanStack Oracles laws. Model sensitive state transitions with tla-ts. Check responsive layout, keyboard use, errors, retries and persistence. Distinguish passing, failing, blocked and inapplicable checks.
6. **Test the visitor experience.** For a new or changed interface, follow the [visitor test playbook](references/critic.md) on the affected journeys. Check the rendered outcome and recovery. When asked for a critique or visitor audit, write [CRITIC.md](references/critic-report.md) by default and leave the app unchanged unless fixes are explicitly requested. For routine builds, include observations in the existing handoff. Keep blocked checks visible.
7. **Deliver.** Follow [Delivery](references/delivery.md) for TanStack Source and Cloudflare. Honor existing remotes and release permissions. Report what works, what was tested, assumptions, remaining risks and the actual deployment state. Never imply a release from a local build.

Use references selectively. Keep small tasks small. Do not require a separate interview skill, private MCP server or additional coding agent.
