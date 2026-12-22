# Skills

A collection of reusable [Agent Skills](https://agentskills.io/specification). Each skill lives in its own directory and can be installed independently.

## Catalog

| Skill | Use it for | Install |
| --- | --- | --- |
| [Glassart UI](glassart-ui/SKILL.md) | Build Astryx and StyleX interfaces with Glassart colors, typography, icons and anti-slop checks | [`glassart-ui`](#glassart-ui) |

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

## Glassart UI

Use Astryx components and StyleX with the [Glassart theme](glassart-ui/assets/glassart.css). Sky, Peach, Sage and Mist support light and dark modes. The skill bundles Patrick Hand, Nunito Sans and [40 hand-drawn icons](glassart-ui/references/icons.md) covering all 30 built-in Astryx icon names in v0.7.33 plus 10 Glassart extras. Astryx supplies sizing, spacing, elevation and interactions.

The skill includes [integration instructions](glassart-ui/references/web.md) and [anti-slop UI checks](glassart-ui/references/ui-quality.md). Installing the skill makes this guidance available to your agent. Ask the agent to apply it to your project when ready.

Install only Glassart UI and follow the prompts to select your agent and installation scope.

```sh
npx skills add avriyyy/skills --skill glassart-ui
```

For a global installation across projects, append `--global`.

**Example prompt**

> Use glassart-ui to build a responsive account settings page with Sky and Mist accents, light and dark modes, and an accessible save flow. Keep the existing routes and API.

## Adding a skill

1. Create a top-level folder named after the skill, such as `my-skill/`.
2. Add `SKILL.md` with YAML frontmatter. Set `name` to the folder name and use `description` to explain what the skill does and when to use it.
3. Include only the supporting files the skill needs in `references/`, `assets/`, `scripts/`, or `agents/`.
4. Add a catalog row and a section with a skill-specific installation command, replacing the value after `--skill` with the new name. Include one example prompt.
5. From the repository root, run `npx skills add . --list` and confirm the new skill appears.
