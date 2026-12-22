---
name: glassart-ui
description: Build, restyle, or review interfaces using Astryx and StyleX with Glassart colors, Patrick Hand and Nunito Sans typography, and hand-drawn icons. Use for Glassart UI requests, Sky, Peach, Sage or Mist themes, Astryx customization, and Glassart icon work.
---

# Glassart UI

Use Astryx for components and interaction patterns. Apply Glassart through the theme, fonts and icon registry. Preserve the product's language, real data, routes and workflows.

1. Identify the main task and read the [UI quality checks](references/ui-quality.md). Keep focused edits within scope. Inspect the installed packages, theme provider, CSS order, StyleX build and existing component usage.
2. Follow [web integration](references/web.md). Compose actual Astryx controls with their documented variants and sizes. Use StyleX for custom layout. Retain Astryx spacing, type scale, radii, elevation, keyboard behavior, transitions and loading states. Avoid extra blur and decorative motion.
3. Apply the [palette and typography](references/foundations.md). Use Sky by default, with Peach, Sage and Mist as alternatives. Keep light and dark mode independent of accent. Use Patrick Hand for headings and short button labels, Nunito Sans for reading and form text.
4. Use the [Glassart icon catalog](references/icons.md) through the theme, including icons inside controls. Give icon-only actions accessible names.
5. Verify the rendered result at narrow and wide widths. Check real content, focus, errors, empty and pending states, both modes and any supported accent choices. Report what was tested and any limitations.

For a bounded edit in another stack, map the requested Glassart roles locally. Avoid migrating unrelated screens or installing a second component system without a migration request.
