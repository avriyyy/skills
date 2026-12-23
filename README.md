# Uniflow Skills

[![Skills CLI](https://img.shields.io/badge/skills.sh-CLI-171717)](https://skills.sh/docs)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-specification-45556C)](https://agentskills.io/specification)

Reusable agent skills for building web applications and analyzing Binance markets. Choose the full web workflow, an individual web specialist or the standalone Vela skill.

[Quick start](#quick-start) · [Skill catalog](#skill-catalog) · [Examples](#examples) · [Vela](#vela-market-analysis) · [Technical stack](#technical-stack) · [Maintenance](#maintenance)

## Quick start

Install **Uniflow Web** for the complete web workflow. It includes all six specialist workflows and their resources in one package.

```sh
npx skills add avriyyy/uniflow-skills --skill uniflow-web
```

Use Node.js with npm and Git. Follow the [Skills CLI](https://github.com/vercel-labs/skills) prompts to select your agent and installation scope. Append `--global` to make the skill available across projects.

Open your agent's skill picker and choose **Uniflow Web**, or enter `$uniflow-web` in agents that support skill mentions. With no prompt, the agent asks whether you want to explore an idea, start a new site or improve an existing one.

### Communication

All skills include [Caveman Full](uniflow-web/references/writing.md) by default. Chat replies stay brief and use your language. Website copy, documentation and reviews use natural prose. New writing uses ordinary hyphens in place of long dashes.

Use `/caveman lite`, `/caveman full`, `/caveman ultra` or `/caveman off` in your prompt to change the style. No separate skill is required.

## Skill catalog

Each skill installs independently. Uniflow Web includes the six web specialists. Install Vela separately.

| Skill | Best for | Expected result |
| --- | --- | --- |
| [**Uniflow Web**](uniflow-web/SKILL.md) | A complete site or redesign | A guided workflow from product brief to verified delivery |
| [Plan](uniflow-plan/SKILL.md) | Exploring an idea or defining an MVP | A PRD with Mermaid diagrams, data contracts and traceable acceptance criteria |
| [Style](uniflow-style/SKILL.md) | Designing or refining an interface | Responsive Glassflow UI adapted to your frontend |
| [Webframe](uniflow-webframe/SKILL.md) | Building a full-stack feature | A working flow across routes, forms, domain logic and storage |
| [Verify](uniflow-verify/SKILL.md) | Checking behavior and edge cases | Reproducible checks, counterexamples and coverage limits |
| [Critic](uniflow-critic/SKILL.md) | Exploring an existing app as a visitor | A CRITIC.md report with observed problems, evidence and retest steps |
| [Deploy](uniflow-deploy/SKILL.md) | Preparing a review or release | Readiness findings, release evidence and a rollback plan |
| [**Vela**](uniflow-vela/SKILL.md) | Reviewing Binance spot or perpetual markets | A Vela screenshot, conditional trading plan and automatic price alerts, or a reason to wait |

### Install a specialist

Run the command for the skill you want.

```sh
npx skills add avriyyy/uniflow-skills --skill uniflow-plan
npx skills add avriyyy/uniflow-skills --skill uniflow-style
npx skills add avriyyy/uniflow-skills --skill uniflow-webframe
npx skills add avriyyy/uniflow-skills --skill uniflow-verify
npx skills add avriyyy/uniflow-skills --skill uniflow-critic
npx skills add avriyyy/uniflow-skills --skill uniflow-deploy
npx skills add avriyyy/uniflow-skills --skill uniflow-vela
```

To browse the collection interactively, run `npx skills add avriyyy/uniflow-skills`. Append `--list` to inspect the catalog without installing anything.

## Examples

### Build a product with one skill

> Use $uniflow-web to build a booking site for a photography studio. Help me decide how reservations work, then implement the first release. Verify that two visitors cannot book the same slot. Keep it local.

The agent asks about unresolved decisions in your language, using native questions where available. You can choose a recommendation, type your own answer or delegate a decision. The agreed brief carries forward across stages.

### Start at a specific stage

| Skill | Example prompt |
| --- | --- |
| `$uniflow-plan` | Interview me about cancellations and deposits. Save the agreed booking rules in PRD.md with a flowchart and conflict scenarios. |
| `$uniflow-style` | Redesign the calendar in Sage with a subtle studio backdrop. Keep our existing framework. |
| `$uniflow-webframe` | Implement the reservation form and enforce slot ownership in storage. |
| `$uniflow-verify` | Reproduce a double booking with two clients and turn the failure into a regression test. |
| `$uniflow-critic` | Try booking as a first-time visitor on desktop and mobile. Check the confirmation after reload. Write CRITIC.md without changing the app. |
| `$uniflow-deploy` | Check the preview environment and rollback plan. Do not publish yet. |

## Vela market analysis

Connect [LuxAlgo MCP](https://www.luxalgo.com/mcp/) and keep your signed-in [Vela chart](https://vela.luxalgo.com/chart) visible. Use an agent with image support and Python 3.9+. The skill reads public Binance candles and can use an existing OpenMarket data connection for the same instrument. It needs no exchange credentials.

| Command | Market |
| --- | --- |
| `$uniflow-vela BTCUSDT.P 15M` | Binance perpetual, 15 minutes |
| `$uniflow-vela ETHUSDT 4H` | Binance spot, 4 hours |
| `$uniflow-vela SOLUSDT.P 1H --no-alerts` | Annotate the hourly chart without setting alerts |

**Live commands update the active Vela pane and automatically create one-time price alerts for a verified setup.** Entry, stop, TP1 and TP2 are independent notifications. If price is already in the entry zone, the report flags it immediately. Review remaining alerts when the plan expires. The skill never places orders.

The agent checks closed candles on two timeframes, marks relevant structure and returns a screenshot. Each target covers 50% of the original position. From the least favorable entry, TP1 must offer at least 1:1 risk to reward and TP2 at least 1:2. A failed setup returns WAIT without alerts. Missing market evidence returns BLOCKED.

[Technical playbook](uniflow-vela/references/analysis.md) · [Uniflow Structure indicator](uniflow-vela/assets/uniflow-structure.pine) · [Alert behavior](uniflow-vela/references/alerts.md) · [Vela tools](uniflow-vela/references/vela.md)

## Planning documents

`uniflow-plan` turns the agreed interview into a project file. `uniflow-web` uses the same document before building a new product. Use the existing documentation layout or start with `PRD.md` at the project root. For a single feature or a technical decision, the agent can use `SPEC.md` or `RFC.md`. Ask for chat only to skip file writes.

[Document guide](uniflow-plan/references/planning.md) · [Worked PRD](uniflow-plan/assets/planning/PRD.md) · [Example JSON Schema](uniflow-plan/assets/planning/reservation.schema.json)

## Visitor testing

Use **Uniflow Critic** when an interface is ready to try. Provide a URL, running app or local project. The agent follows visible controls, checks the result, tries recovery and records what it could actually test. It preserves the application and writes `CRITIC.md` in the target project by default.

Choose **Verify** for executable checks of product rules. Choose **Critic** to find what breaks or confuses a visitor in the rendered experience. A Critic finding can become a Verify regression test.

[Visitor test playbook](uniflow-critic/references/critic.md) · [Report format](uniflow-critic/references/critic-report.md) · [Example CRITIC.md](uniflow-critic/assets/critic/CRITIC.md) · [Report checker](uniflow-critic/scripts/check-critic.py)

## Technical stack

The defaults below guide new projects. Existing projects retain their stack unless you request a migration. Installing a skill adds instructions and resources without provisioning services or installing application dependencies.

| Area | Defaults and guides |
| --- | --- |
| [Visual direction](uniflow-web/references/visual-direction.md) | Custom art direction, optional background illustrations and responsive layouts |
| [Glassflow UI](uniflow-web/references/foundations.md) | Sky, Peach, Sage and Mist, light and dark modes, two fonts and [40 hand-drawn icons](uniflow-web/references/icons.md) |
| [Interaction design](uniflow-style/references/ux.md) | Component motion, accessible navigation, form validation, loading states and error recovery |
| [Frontend](uniflow-web/references/web.md) | TanStack Start, SolidJS, TypeScript and StyleX with isolated React-based Astryx controls |
| [Application and data](uniflow-web/references/architecture.md) | Effect, Formisch, Valibot, Drizzle ORM, Turso and TanStack DB |
| [Verification](uniflow-web/references/verification.md) | AEL specifications, behavior examples, TanStack Oracles and bounded tla-ts models |
| [Delivery](uniflow-web/references/delivery.md) | TanStack Source and Cloudflare Workers |

### Optional connections

Choose Clerk, Turso, TanStack Source and Cloudflare independently. Plan records provider choices and Webframe uses local fixtures. For authorized account work, Web and Deploy check available MCP connections and offer setup, manual steps or local-only work. Connecting an account does not authorize deployment.

See the [service connection guide](uniflow-web/references/services.md) for provider documentation and access checks.

## Maintenance

Edit each skill's instructions in its own `SKILL.md` and agent metadata in `agents/openai.yaml`. Shared web guides, assets and scripts are maintained in `uniflow-web/`. Vela owns its resources and shares only the writing rules.

After changing shared resources, run these commands from the repository root with Python 3.9 or newer.

```sh
python3 scripts/sync-skills.py
python3 scripts/sync-skills.py --check
python3 -B -m unittest discover -s tests
npx skills add . --list
```

Review stale resources and commit the synchronized copies together. The check detects missing or changed copies and broken local links inside each skill.
