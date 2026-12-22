# SolidJS, Astryx and Glassflow UI

Use TanStack Start's Solid renderer for routes, SSR, data and page layout. Astryx core 0.7.33 uses React. Isolate React in one lazy panel for a related group of interactive controls. Do not render React components directly as Solid JSX or switch the whole app to React. For a project that forbids React, disclose the constraint and resolve it before substituting components.

## Connect the bundled example

1. Verify compatible peer versions for Solid, React, react-dom, @astryxdesign/core and @astryxdesign/theme-neutral. Match core and Neutral versions. Configure the StyleX compiler for the project's build. Use the Solid JSX transform for .tsx and keep React element creation in .ts files.
2. Copy [AstryxPanel.tsx](../assets/AstryxPanel.tsx), [panel.ts](../assets/panel.ts), [glassflow-icons.ts](../assets/glassflow-icons.ts), [glassflow.css](../assets/glassflow.css), [tokens.css](../assets/tokens.css) and the [fonts with licenses](../assets/fonts/) into one local directory. The registry already embeds the paths. Individual SVGs are available for native Solid markup.
3. Import these styles once in the global entry in this order. Respect existing resets and avoid duplicate imports.

```ts
import "@astryxdesign/core/reset.css"
import "@astryxdesign/core/astryx.css"
import "@astryxdesign/theme-neutral/theme.css"
import "./assets/glassflow.css"
```

4. Set the chosen accent on html (for example `data-glassflow="sky"`) before paint. Keep a persistent Solid wrapper with `data-astryx-theme="neutral"` and color-scheme matching the selected mode for SSR. Use one shared preference for both renderers. The root Astryx Theme synchronizes document attributes and removes them on unmount. Keep the panel mounted across route changes where practical. Test portals, theme changes and teardown.
5. In a Solid component pass data and callbacks to the panel. Adapt this example to a real action. The example renders a single button to demonstrate the boundary.

```tsx
import { createSignal } from "solid-js"
import { AstryxPanel } from "./assets/AstryxPanel"

export function Preferences() {
  const [dark, setDark] = createSignal(false)
  const mode = (): "dark" | "light" => dark() ? "dark" : "light"
  return (
    <main data-astryx-theme="neutral" data-ga-canvas="" style={{ "color-scheme": mode() }}>
      <h1>Preferences</h1>
      <AstryxPanel mode={mode()} label={dark() ? "Light mode" : "Dark mode"}
        onAction={() => setDark(value => !value)} />
    </main>
  )
}
```

## Adapt safely

- Replace the sample action in panel.ts with the actual Astryx subtree. Keep one React root per cohesive surface. Update it with new props and dispose it on unmount. Keep Formisch and the source of truth for form values in Solid. Pass serializable values and event callbacks across the client boundary. Never pass framework-specific children or hooks between renderers.
- Use StyleX `stylex.attrs` on Solid DOM elements and `stylex.props` for React DOM. Use documented Astryx variants, sizes and xstyle slots. Preserve component layout, spacing, radii, interaction, motion and loading states. Avoid additional blur or animated decoration.
- Render meaningful content and critical navigation in Solid SSR. Keep an accessible native path for critical actions before hydration. The included panel is client-only, with a native fallback on load failure. Adapt the fallback when changing the action. Check keyboard and focus behavior on recovery.
- Set data-glassflow to sky, peach, sage, mist or a [custom theme](visual-direction.md) independently of light and dark mode. Follow the theme control below. Use data-ga-canvas once on a continuous background or on individual catalog stages.
- Verify the production build, hydration, lazy chunk failure, unmount during import, mode changes and identity changes. Inspect actual computed fonts on headings, buttons and fields. Check the 40 paths, internal control icons and menus. Verify mobile wrapping, zoom, motion preferences and contrast across supported modes. Aim for 4.5:1 for normal text and 3:1 for large text and essential UI boundaries.

## Persistent navigation

For long landing pages with section links, default to a sticky topbar unless the brief specifies another behavior. Place it at the page root outside the hero and short or clipped containers. Use top: 0, an appropriate stacking order below dialogs, and a legible surface over scrolled content. Reserve the actual header height plus breathing room with scroll-padding on the scrolling element. Avoid duplicate navigation bars.

Keep the brand and main action reachable on small screens. Give the menu button an accessible name, expanded state and controls relationship. Close on selection or Escape and return focus appropriately. Test at the beginning, middle and end of the page, direct fragment loads, keyboard focus, mobile widths and zoom. Confirm the bar stays visible and each target heading clears it.

## Theme control

Default to a circular navbar button that toggles Light and Dark on click or tap. Use the Glassflow UI sun and moon icons and an accessible name. Respect the user's explicit mode, then saved settings, then system preference. Keep the Solid shell, Astryx Theme, portals and document color scheme synchronized.

For **Apply all**, copy [ThemeSwitch.tsx](../assets/ThemeSwitch.tsx), [theme-switch.css](../assets/theme-switch.css) and the sun.svg and moon.svg files from [icons](../assets/icons/) with their relative paths intact. Render `<ThemeSwitch onMode={setMode} />` in the Solid navbar and pass the same mode signal to AstryxPanel. Use the Glassflow UI CSS variables --ga-a and --ga-b for the page gradient. For a fixed accent, implement just the mode button and leave data-glassflow unchanged.

- Hovering the circle reveals four short, rounded arcs around the button. Arrange Sky, Peach, Sage and Mist clockwise from the upper left. Reserve a 56px square around the 34px button, keep the center clickable and mark the selected arc with a dot. Entering an arc applies and saves its accent.
- Clicking the center changes only mode. Touch users open the ring with an adjacent chevron and tap an arc. Keep the ring inside its reserved space. If the layout is constrained, use only the free arc around the button. Never overlap neighboring controls or shift them on hover.
- Support ArrowDown from the circle, Tab between choices, Enter or Space to select, and Escape to dismiss. Respect reduced motion. Keep preferences local and tolerate storage failures.
- Verify all eight mode and accent combinations, persisted selection, readable surfaces, sticky navigation, keyboard navigation and mobile tap targets. Use actual pointer movement through all four arcs and verify their bounds against adjacent controls.
