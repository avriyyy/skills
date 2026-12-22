# shadcn/ui integration

## Inspect the target

Read components.json, the generated CSS, the theme provider, and nearby component usage. Check the package manager, registry style, primitive library, icon library, font setup, aliases, and CSS variable syntax. Use the project's existing UI imports. Follow the official [theming guide](https://ui.shadcn.com/docs/theming) and [components.json reference](https://ui.shadcn.com/docs/components-json) for the installed setup.

For a new project use the requested stack with the standard shadcn setup and CSS variables enabled. Keep the preset's generated defaults. Avoid reinitializing an existing app, replacing customized components, or adding a second styling engine. If the project has no shadcn setup and only needs colors, adapt its theme tokens directly.

## Apply the palette

1. Copy [glassart.css](../assets/glassart.css) and [tokens.css](../assets/tokens.css) into the same project-owned style directory. Import glassart.css once. It imports tokens.css. No font, icon, component, or animation files are needed.
2. The CSS assumes full color values, as used by Tailwind v4 shadcn themes. Retain the generated semantic utility mappings, including the existing theme inline block. Keep CSS imports at the top, after the preset imports. If a later default wins, place the overrides after the defaults or adjust the scope to match the project's theme selector.
3. Set data-glassart on the same root that owns the dark class, typically html. Put data-ga-canvas on a single existing page surface only when a gradient is desired. Keep both settings available to portal content through the root.
4. Use built-in variants and semantic utilities such as bg-card, text-card-foreground, bg-primary, text-primary-foreground and border-input. Keep utility names, focus treatment, disabled behavior, sizes, and icon components intact.
5. If the user wants an accent picker, set data-glassart to sky, peach, sage or mist without changing the mode. Use the existing preference mechanism. Reuse the existing shadcn dropdown or select and provide a visible selected state.

Example for a CSS entry point with its other imports already present.

```css
@import "./glassart/glassart.css";
```

Example static markup for dark Sage. In an app, let the theme provider manage the dark class.

```html
<html class="dark" data-glassart="sage">
  <body class="bg-background text-foreground" data-ga-canvas>
    <!-- Existing application -->
  </body>
</html>
```

For legacy hsl(var(--token)) consumers, convert values to the expected channels and preserve alpha where supported, or map those utilities to complete colors first. Never insert hex values inside hsl(). With a data-theme provider, adapt the dark selector to its actual attribute. If using a scoped preview, ensure its portal host inherits the same scope and mode.

## Acceptance checks

- Compare the same shadcn controls before and after. Font family, font size, icon paths, geometry, radii, shadows, blur, transitions, and event handlers should remain unchanged in a color-only edit.
- Test supported light and dark modes, including menus rendered in portals. Check all exposed accents, selection, hover, focus-visible, destructive actions, invalid fields and disabled states. Confirm toggling mode retains the accent.
- Measure composite contrast on the actual surface. Aim for 4.5:1 for body text and 3:1 for meaningful boundaries and focus indicators. Check preset opacity modifiers. Correct failing color pairs at the semantic layer.
- Check compact and wide layouts, keyboard-only use and reduced transparency. Removing data-glassart should restore the preset colors. Report any behavior that was not exercised.
