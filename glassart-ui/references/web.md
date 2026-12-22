# Astryx integration

## Set up the theme

Inspect the lockfile and follow the installed [Astryx](https://astryx.atmeta.com/components) APIs. This React example uses matching versions of @astryxdesign/core and @astryxdesign/theme-neutral (tested with 0.7.33). Use the project's package manager and honor peer dependencies. For new layouts configure StyleX with the project's bundler. The built theme ships compiled CSS.

Copy [glassart.css](../assets/glassart.css), [tokens.css](../assets/tokens.css), [glassart-icons.tsx](../assets/glassart-icons.tsx) and the entire fonts directory under one local assets directory. Keep paths relative. The registry embeds the SVG paths. Source SVGs are only needed for editing or standalone use.

Set `data-glassart="sky"` on the document html element before first paint. Apply the following imports once, in order, in the global entry. Keep the existing application root and integrate the theme where the provider lives. In server-rendered apps keep interactive controls and the theme object in the client boundary.

```tsx
import "@astryxdesign/core/reset.css"
import "@astryxdesign/core/astryx.css"
import "@astryxdesign/theme-neutral/theme.css"
import "./assets/glassart.css"
import { Theme } from "@astryxdesign/core/theme"
import { Icon } from "@astryxdesign/core/Icon"
import { Button } from "@astryxdesign/core/Button"
import { glassartTheme } from "./assets/glassart-icons"

export function Example({ dark, save }: { dark: boolean, save: () => void }) {
  return (
    <Theme theme={glassartTheme} mode={dark ? "dark" : "light"}>
      <main data-ga-canvas="">
        <h1>Preferences</h1>
        <p><Icon icon="ga:moon" /> Dark mode is {dark ? "on" : "off"}.</p>
        <Button variant="primary" label="Save" onClick={save} />
      </main>
    </Theme>
  )
}
```

The registry keeps Neutral's theme name to match its compiled selectors. Pass the theme object so the hand-drawn overrides reach internal controls. For a custom theme, merge the icon maps into its existing registry and adjust the CSS scope to its actual theme name. Preserve unrelated overrides.

## Compose the screen

- Use Astryx components, slots and documented size props first. Use StyleX for app-specific layout and responsive rules. Pass xstyle only where supported. Avoid overriding generated class names.
- Use data-ga-canvas once on a continuous background, or on individual demo stages in a component catalog. Leave it off for a plain base.
- Set document.documentElement.dataset.glassart to sky, peach, sage or mist. Reuse existing preference storage. If requested, use a labeled navbar menu with a visible current choice. Theme mode controls light-dark() independently.
- Keep focus rings, disabled behavior, reduced motion and semantic status cues. Use the existing loading and error patterns.

## Verify

Inspect computed fonts on headings, button labels and fields after fonts load. Check that the registry renders Glassart paths for both direct icons and built-in slots. Exercise keyboard navigation, dialogs and portaled menus. Check all eight mode and accent pairs, reduced transparency and mobile wrapping. Aim for 4.5:1 normal text contrast and 3:1 for large text and essential UI boundaries.
