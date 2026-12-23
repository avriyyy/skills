# Uniflow Skills

[![Skills CLI](https://img.shields.io/badge/skills.sh-CLI-171717)](https://skills.sh/docs)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-specification-45556C)](https://agentskills.io/specification)

Reusable agent skills for building web applications and analyzing Binance markets. Choose the full web workflow, an individual web specialist or the standalone OpenMarket skill.

[Quick start](#quick-start) · [Skill catalog](#skill-catalog) · [Examples](#examples) · [OpenMarket](#openmarket-analysis) · [Technical stack](#technical-stack) · [Maintenance](#maintenance)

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

Each skill installs independently. Uniflow Web includes the six web specialists. Install Uniflow OM separately.

| Skill | Best for | Expected result |
| --- | --- | --- |
| [**Uniflow Web**](uniflow-web/SKILL.md) | A complete site or redesign | A guided workflow from product brief to verified delivery |
| [Plan](uniflow-plan/SKILL.md) | Exploring an idea or defining an MVP | A PRD with Mermaid diagrams, data contracts and traceable acceptance criteria |
| [Style](uniflow-style/SKILL.md) | Designing or refining an interface | Responsive Glassflow UI adapted to your frontend |
| [Webframe](uniflow-webframe/SKILL.md) | Building a full-stack feature | A working flow across routes, forms, domain logic and storage |
| [Verify](uniflow-verify/SKILL.md) | Checking behavior and edge cases | Reproducible checks, counterexamples and coverage limits |
| [Critic](uniflow-critic/SKILL.md) | Exploring an existing app as a visitor | A CRITIC.md report with observed problems, evidence and retest steps |
| [Deploy](uniflow-deploy/SKILL.md) | Preparing a review or release | Readiness findings, release evidence and a rollback plan |
| [**Uniflow OM**](uniflow-om/SKILL.md) | Screening momentum or reviewing a Binance pair | An OpenMarket chart, conditional trading plan and one entry alert, or a reason to wait |

### Install a specialist

Run the command for the skill you want.

```sh
npx skills add avriyyy/uniflow-skills --skill uniflow-plan
npx skills add avriyyy/uniflow-skills --skill uniflow-style
npx skills add avriyyy/uniflow-skills --skill uniflow-webframe
npx skills add avriyyy/uniflow-skills --skill uniflow-verify
npx skills add avriyyy/uniflow-skills --skill uniflow-critic
npx skills add avriyyy/uniflow-skills --skill uniflow-deploy
npx skills add avriyyy/uniflow-skills --skill uniflow-om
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

## OpenMarket analysis

Install **Uniflow OM** independently and connect [OpenMarket MCP](https://openmarket.xyz/). Enable chart control and, for automatic price notifications, **Alerts and watchlists**. Use an agent with image support and Python 3.9+. No exchange credentials or trading access are needed.

| Command | Market |
| --- | --- |
| `$uniflow-om` | Screen Binance USDT perpetuals automatically |
| `$uniflow-om --spot` | Screen Binance USDT spot pairs for long setups |
| `$uniflow-om 15M` | Screen perpetuals and keep the execution timeframe at 15 minutes |
| `$uniflow-om BTCUSDT.P` | Find the momentum timeframe for one pair |
| `$uniflow-om BTCUSDT.P 5M` | Binance perpetual, 5 minutes |
| `$uniflow-om ETHUSDT 4H` | Binance spot, 4 hours |
| `$uniflow-om SOLUSDT.P 1H --no-alerts` | Review the hourly chart without arming alerts |

With no arguments, the [automatic screener](uniflow-om/references/screener.md) compares up to 32 liquid crypto pairs by turnover, volume growth and momentum. It starts at 15M and checks eight timeframes from 1M to 1W for up to three finalists. It chooses one execution timeframe and one setup or reports why it is waiting. Screening alone creates no alerts.

OpenMarket supplies candles and renders a temporary chart by default. The agent compares closed order flow, open interest where applicable and nearby volume profile levels. It looks for a future pullback or retest even if the current price offers poor risk to reward. The annotated PNG shows one conditional setup or a clearly labeled projection awaiting a breakout. If neither has credible levels, the agent explains why. Unconfirmed breakout projections do not create alerts.

TP1 closes 50% at **exactly 1R** before costs. Its distance from the least favorable entry equals the distance to the stop. TP2 covers the remaining 50% at a structural target of **at least 2R**, including costs when modeled.

The position diagram uses the exact entry, stop and TP2 with a dashed line at TP1. The entry zone and position span the plan's review window, subject to OpenMarket's two-bar drawing minimum. The full summary stays in chat.

**Only entry can trigger a notification.** A verified setup requests one OpenMarket alert at the nearest entry boundary, expiring at the review deadline. If price is already in the zone, the agent reports it immediately and skips the alert. SL, TP1 and TP2 stay in the plan without notifications. The skill never executes trades.

[Technical playbook](uniflow-om/references/analysis.md) · [Order flow](uniflow-om/references/order-flow.md) · [Alert behavior](uniflow-om/references/alerts.md) · [Chart operations](uniflow-om/references/openmarket.md)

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

Edit each skill's instructions in its own `SKILL.md` and agent metadata in `agents/openai.yaml`. Shared web guides, assets and scripts are maintained in `uniflow-web/`. OpenMarket owns its resources and shares only the writing rules.

After changing shared resources, run these commands from the repository root with Python 3.9 or newer.

```sh
python3 scripts/sync-skills.py
python3 scripts/sync-skills.py --check
python3 -B -m unittest discover -s tests
npx skills add . --list
```

Review stale resources and commit the synchronized copies together. The check detects missing or changed copies and broken local links inside each skill.
