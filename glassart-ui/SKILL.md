---
name: glassart-ui
description: Build, restyle, or review shadcn/ui interfaces with the Glassart color palette and built-in anti-slop UI checks. Use for Glassart themes, Sky, Peach, Sage or Mist color variants, or a color-only Glassart migration that preserves shadcn components and behavior.
---

# Glassart UI

Use shadcn/ui as the design system. Glassart supplies **color only**. Preserve the product's language, real data, routes, and workflows.

## Choose the implementation

1. Read the [UI quality checks](references/ui-quality.md) and identify the decision or action the screen supports. Remove filler from new designs. Keep focused edits within the requested scope.
2. Inspect the target project's components.json, global stylesheet, theme provider, installed UI components, and package manager. Use the existing shadcn preset, primitives, component API, variants, sizes, and defaults. For new shadcn projects, keep the generated font and icon choices. Never install a separate Glassart font or icon set.
3. Read [Palette and roles](references/foundations.md) and [Integration](references/web.md). Use [the theme](assets/glassart.css) with its [color variables](assets/tokens.css). Map existing semantic roles once at the theme root. Keep all component classes and interaction logic intact during a color-only restyle.
4. For new features, compose actual shadcn components from the project. Add missing components using the project's configured registry and tooling. Keep existing local changes. For an existing product without shadcn, do not migrate frameworks for a color-only request. Apply the same semantic colors to the existing equivalents and disclose that adaptation.
5. Verify the result with the [acceptance checks](references/web.md#acceptance-checks). Report evidence and limitations. For a review request, report findings and leave files unchanged.

## Keep the boundary clear

- Use one accent pair at a time. Default to Sky and retain the product's color mode. Offer a theme picker only when requested. Keep mode and accent independent.
- Limit Glassart to foregrounds, background colors, optional canvas gradients, surface alpha, borders, and focus colors. Preserve the preset's typography, icons, spacing, shape, shadow, blur, motion, keyboard handling, and accessibility semantics.
- Do not introduce hand-drawn artwork, replacement controls, new backdrop filters, custom animations, or global resets as part of the theme. Leave existing product branding alone.
- Keep the project's destructive, status, and data visualization colors where they carry meaning. Check contrast on the actual composite. Never rely on hue alone to convey state.
