# Skills

A collection of reusable [Agent Skills](https://agentskills.io/specification). Each skill lives in its own directory and can be installed independently.

## Catalog

| Skill | Use it for | Install |
| --- | --- | --- |
| [Glassart UI](glassart-ui/SKILL.md) | Design, build, or review interfaces with the Glassart design system | [`glassart-ui`](#glassart-ui) |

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

Includes Wonder component references, design tokens, hand-drawn SVG icons, local fonts, motion guidance, and an [offline form example](glassart-ui/assets/form.html). The built-in [anti-slop UI checks](glassart-ui/references/ui-quality.md) cover layout, content, visual hierarchy, and working interactions. No separate skill or Wonder connection is required.

Install only Glassart UI and follow the prompts to select your agent and installation scope.

```sh
npx skills add avriyyy/skills --skill glassart-ui
```

For a global installation across projects, append `--global`.

**Example prompt**

> Use glassart-ui to build a responsive account settings page with Sky and Mist accents, light and dark modes, and an accessible save flow. Keep the existing routes and API.

Keep both font licenses alongside redistributed font files.

## Adding a skill

1. Create a top-level folder named after the skill, such as `my-skill/`.
2. Add `SKILL.md` with YAML frontmatter. Set `name` to the folder name and use `description` to explain what the skill does and when to use it.
3. Include only the supporting files the skill needs in `references/`, `assets/`, `scripts/`, or `agents/`.
4. Add a catalog row and a section with a skill-specific installation command, replacing the value after `--skill` with the new name. Include one example prompt.
5. From the repository root, run `npx skills add . --list` and confirm the new skill appears.
