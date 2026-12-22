# Skills

A collection of reusable [Agent Skills](https://agentskills.io/specification). Each skill lives in its own directory and can be installed independently.

## Catalog

| Skill | Use it for | Install |
| --- | --- | --- |
| [Glassart UI](glassart-ui/SKILL.md) | Design, build, or review interfaces with the Glassart design system | [`glassart-ui`](#glassart-ui) |

## Before installing

Install Node.js with npm, and Git. This repository is private. Use a GitHub account with read access and configure [GitHub SSH authentication](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

List the available skills without installing them.

```sh
npx skills add git@github.com:avriyyy/skills.git --list
```

The commands below use the [Skills CLI](https://github.com/vercel-labs/skills). Choose one installation scope per skill. The `--skill` flag selects a single skill even as the collection grows. Omit `-y` to review the installation before confirming.

## Glassart UI

Includes Wonder component references, design tokens, hand-drawn SVG icons, local fonts, motion guidance, and an [offline form example](glassart-ui/assets/form.html). No Wonder connection is needed after installation.

**Install for Codex in one project**
Run from the project root. The skill goes into `.agents/skills/glassart-ui/`.

```sh
npx skills add git@github.com:avriyyy/skills.git --skill glassart-ui --agent codex -y
```

**Install for Codex across projects**
Run from any directory. The skill goes into `~/.agents/skills/glassart-ui/`.

```sh
npx skills add git@github.com:avriyyy/skills.git --skill glassart-ui --agent codex --global -y
```

**Try it**
Start a new Codex session and mention the skill by name.

> $glassart-ui Build a responsive account settings page with Sky and Mist accents, light and dark modes, and an accessible save flow. Keep the existing routes and API.

Keep both font licenses alongside redistributed font files.

## Adding a skill

1. Create a top-level folder named after the skill, such as `my-skill/`.
2. Add `SKILL.md` with YAML frontmatter. Set `name` to the folder name and use `description` to explain what the skill does and when to use it.
3. Include only the supporting files the skill needs in `references/`, `assets/`, `scripts/`, or `agents/`.
4. Add a catalog row and a section with project and global installation commands, replacing the value after `--skill` with the new name. Include one example prompt.
5. From the repository root, run `npx skills add . --list` and confirm the new skill appears.
