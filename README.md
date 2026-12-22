# Skills

Reusable Agent Skills. Each top-level skill directory contains its own instructions, references, and assets.

## [Glassart UI](glassart-ui/SKILL.md)

Use `$glassart-ui` for a new interface, a focused restyle, or an implementation review. The skill includes the original Wonder component references, token aliases, hand-drawn icons, local fonts, interaction guidance, and a plain HTML form example.

> $glassart-ui Build a responsive account settings page with Sky and Mist accents, light and dark modes, and an accessible save flow. Keep the existing routes and API.

### Local use with Codex

From a checkout of this repository, link the skill into your user skills directory if it is not already installed.

```sh
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
ln -s "$PWD/glassart-ui" "${CODEX_HOME:-$HOME/.codex}/skills/glassart-ui"
```

Start a new session to refresh skill discovery. The [form example](glassart-ui/assets/form.html) works offline when opened locally. Keep the font licenses alongside redistributed font files.
