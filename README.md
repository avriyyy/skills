# Skills

[![skills.sh](https://skills.sh/b/avriyyy/skills)](https://skills.sh/avriyyy/skills)

A collection of reusable [Agent Skills](https://agentskills.io/specification). Each skill lives in its own directory and can be installed independently.

Install **Uniflow Web** for the complete workflow, or pick one specialist for a focused task. Each package carries its own resources. No additional Uniflow installs are required.

## Catalog

| Skill | Use it for | Install |
| --- | --- | --- |
| [Uniflow Web](uniflow-web/SKILL.md) | Brainstorm, specify, build and verify websites with guided questions and Glassflow UI | [`uniflow-web`](#uniflow-web) |
| [Uniflow Discovery](uniflow-discovery/SKILL.md) | Turn an idea into a scoped product brief and acceptance examples | [`uniflow-discovery`](#uniflow-discovery) |
| [Uniflow Style](uniflow-style/SKILL.md) | Design or review Glassflow UI in your existing frontend stack | [`uniflow-style`](#uniflow-style) |
| [Uniflow Webframe](uniflow-webframe/SKILL.md) | Build routes, forms, authentication, server logic and persistence | [`uniflow-webframe`](#uniflow-webframe) |
| [Uniflow Verify](uniflow-verify/SKILL.md) | Check requirements, behavior and state transitions with AEL, Oracles and tla-ts | [`uniflow-verify`](#uniflow-verify) |
| [Uniflow Deploy](uniflow-deploy/SKILL.md) | Check service access, prepare releases and handle authorized deployments | [`uniflow-deploy`](#uniflow-deploy) |

## Installation

Install Node.js with npm and Git. The public repository works without a GitHub account or SSH key.

Run the [Skills CLI](https://github.com/vercel-labs/skills) and follow the prompts to choose skills, agents, and installation scope.

```sh
npx skills add avriyyy/skills
```

To list available skills without installing them, run the following command.

```sh
npx skills add avriyyy/skills --list
```

## Uniflow Web

Install the skill and choose your agent and scope when prompted.

```sh
npx skills add avriyyy/skills --skill uniflow-web
```

Append `--global` to make it available across projects. The skill includes the interview and visual guidance. Installation does not provision services or install the application stack.

### Start a session

Invoke **uniflow-web** from your agent's skill picker or use its mention syntax, such as `$uniflow-web`. No extra prompt is required. The agent asks whether you want to start a website, improve one or explore ideas. It uses the host's question UI when available and numbered chat choices otherwise.

**Example prompts**

> Use uniflow-web to explore a studio booking website. Help me decide how reservations should work. Stop after the brief.

> Use uniflow-web to build the agreed booking flow. Verify retries and competing reservations. Keep deployment local.

### Optional service connections

Choose Clerk for authentication, Turso for hosted data, TanStack Source for repository work or Cloudflare for hosting independently. For account work, Uniflow checks available connections and offers official MCP access, manual setup or local-only work. It provides the relevant setup link if you opt in and the connection is missing. [Connection guide and MCP URLs](uniflow-web/references/services.md).

### Workflow and stack

| Stage | What the agent does |
|---|---|
| [Discover](uniflow-web/references/discovery.md) | Interview in your language, resolve dependencies and agree on a first release |
| [Visual Direction](uniflow-web/references/visual-direction.md) | Choose a preset, a custom theme or Apply all for four switchable accents. Use the compact layout and light/dark toggle. Choose a clean background, describe your own illustration or let the agent design one for your site. |
| [Specify](uniflow-web/references/verification.md) | Bind AEL requirements to code, acceptance examples and checks |
| [Design](uniflow-web/references/web.md) | Use SolidJS and StyleX with isolated React-based Astryx controls and Glassflow UI styling |
| [Build](uniflow-web/references/architecture.md) | Use TanStack Start, Effect, Turso, Drizzle ORM, TanStack DB, Formisch, Valibot and Clerk where applicable |
| [Verify](uniflow-web/references/verification.md) | Exercise real user flows, behavioral laws with TanStack Oracles and bounded models with tla-ts |
| [Deliver](uniflow-web/references/delivery.md) | Prepare review on TanStack Source and deployment to Cloudflare Workers when requested |

Glassflow UI includes Patrick Hand, Nunito Sans, [40 hand-drawn icons](uniflow-web/references/icons.md) and [Sky, Peach, Sage and Mist](uniflow-web/references/foundations.md) in light and dark modes. The [UI quality checklist](uniflow-web/references/ui-quality.md) covers content, accessibility and interaction states.

## Uniflow Discovery

Turn an idea into a scoped product brief and acceptance examples.

```sh
npx skills add avriyyy/skills --skill uniflow-discovery
```

> Use $uniflow-discovery. Explore a studio booking site with me. Resolve cancellations and double bookings. Stop at the brief.

## Uniflow Style

Design or review Glassflow UI in your existing frontend stack.

```sh
npx skills add avriyyy/skills --skill uniflow-style
```

> Use $uniflow-style. Restyle my dashboard with Sage, keep the current framework and check mobile navigation.

## Uniflow Webframe

Build routes, forms, authentication, server logic and persistence.

```sh
npx skills add avriyyy/skills --skill uniflow-webframe
```

> Use $uniflow-webframe. Implement the booking flow from this brief, including validation and atomic slot claims. Keep the existing design.

## Uniflow Verify

Check requirements, behavior and state transitions with AEL, Oracles and tla-ts.

```sh
npx skills add avriyyy/skills --skill uniflow-verify
```

> Use $uniflow-verify. Verify that two users cannot claim the last slot. Report evidence and model limits.

## Uniflow Deploy

Check service access, prepare releases and handle authorized deployments.

```sh
npx skills add avriyyy/skills --skill uniflow-deploy
```

> Use $uniflow-deploy. Check Cloudflare preview readiness and the rollback plan. Do not publish yet.

## Maintaining Uniflow

Edit each skill's entry instructions and agent metadata in its own directory. Shared references, scripts and assets live in `uniflow-web/`. After editing them, run the following commands from the repository root with Python 3.9 or newer. Commit the synchronized copies so each installation works on its own.

```sh
python3 scripts/sync-skills.py
python3 scripts/sync-skills.py --check
```

The check detects missing, changed or stale copies and local Markdown links that leave a skill or point to missing resources. Review stale files before removing them.

## Adding a skill

1. Create a top-level folder named after the skill, such as `my-skill/`.
2. Add `SKILL.md` with YAML frontmatter. Set `name` to the folder name and use `description` to explain what the skill does and when to use it.
3. Include only the supporting files the skill needs in `references/`, `assets/`, `scripts/`, or `agents/`.
4. Add a catalog row and a section with a skill-specific installation command, replacing the value after `--skill` with the new name. Include one example prompt.
5. From the repository root, run `npx skills add . --list` and confirm the new skill appears.
