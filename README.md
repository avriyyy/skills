# Skills

A collection of reusable [Agent Skills](https://agentskills.io/specification). Each skill lives in its own directory and can be installed independently.

## Catalog

| Skill | Use it for | Install |
| --- | --- | --- |
| [Uniflow Web](uniflow-web/SKILL.md) | Brainstorm, specify, build and verify websites with guided questions and Glassart UI | [`uniflow-web`](#uniflow-web) |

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

Append `--global` to make it available across projects. Uniflow Web replaces the former `glassart-ui` skill. Install the new name and remove the old entry from your agent if it still appears. The skill includes the interview and visual guidance. Installation does not provision services or install the application stack.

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
| [Design](uniflow-web/references/web.md) | Use SolidJS and StyleX with isolated React-based Astryx controls and Glassart styling |
| [Build](uniflow-web/references/architecture.md) | Use TanStack Start, Effect, Turso, Drizzle ORM, TanStack DB, Formisch, Valibot and Clerk where applicable |
| [Verify](uniflow-web/references/verification.md) | Exercise real user flows, behavioral laws with TanStack Oracles and bounded models with tla-ts |
| [Deliver](uniflow-web/references/delivery.md) | Prepare review on TanStack Source and deployment to Cloudflare Workers when requested |

Glassart includes Patrick Hand, Nunito Sans, [40 hand-drawn icons](uniflow-web/references/icons.md) and [Sky, Peach, Sage and Mist](uniflow-web/references/foundations.md) in light and dark modes. The [UI quality checklist](uniflow-web/references/ui-quality.md) covers content, accessibility and interaction states.

## Adding a skill

1. Create a top-level folder named after the skill, such as `my-skill/`.
2. Add `SKILL.md` with YAML frontmatter. Set `name` to the folder name and use `description` to explain what the skill does and when to use it.
3. Include only the supporting files the skill needs in `references/`, `assets/`, `scripts/`, or `agents/`.
4. Add a catalog row and a section with a skill-specific installation command, replacing the value after `--skill` with the new name. Include one example prompt.
5. From the repository root, run `npx skills add . --list` and confirm the new skill appears.
