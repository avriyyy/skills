# Web integration

Adapt to the host stack. [Form reference](../assets/form.html) runs offline and demonstrates a two-field panel, native selection, local font loading, busy feedback, and independent mode and accent. Its simulated submission is only for measurement. Keep the project's real handlers, destinations, localization and accessible semantics.

## Working with the assets

- For plain CSS, copy `glassart.css`, `tokens.css` and `fonts/` together to a project-owned directory. Import glassart.css once. It imports the token file. Keep relative URLs working in the production build. Distribute each font with its OFL license. Use icons selectively and keep documentation screenshots outside the shipped UI.
- Place `class="ga"` on the theme root. Set `data-mode="light|dark"` and `data-accent="sky|peach|sage|mist"` there. Set `ga-canvas` on that root or a page child for the product gradient. Use a zero-margin page shell for full bleed. A portal outside this root needs the same theme context. Hydrate from saved preferences or system mode before first paint.
- For a design-token pipeline, transform [tokens.json](../assets/tokens.json) into native or framework equivalents. Follow `aliasOf` by name. Convert pixel dimensions once at the platform boundary. Preserve alpha, line boxes and the case-sensitive font family names. Keep the shared accent and mode mapping in one place.
- Inline the files in [icons](../assets/icons/) with accessible names on the parent controls. An externally loaded image generally cannot inherit the button's currentColor. Preserve viewBox, paths, caps and joins. Set the standalone svg class to `ga-icon`. Prefer the actual font files and vector paths over similar-looking third-party sets.
- The starter stylesheet implements foundation roles and common controls. Compose the remaining masters with the same tokens and [component recipes](components.md). Use a project's accessible component primitives where available.

## CSS usage

| Pattern | Composition |
|---|---|
| Layout | `ga-wrap` owns page width. `ga-grid` creates the responsive tracks. Set item spans at each breakpoint. `--ga-section` is the intended section gap. |
| Panel | `ga-container` is an unpadded width observer. Put `ga-panel` directly inside. Use `ga-glass` alone for a custom layout. Choose `data-glass` from clear, elevated, thick, solid or omit for frosted. |
| Typography | Apply `ga-display`, `ga-title`, `ga-heading`, `ga-body`, `ga-label`, `ga-hint` on semantic elements. |
| Form | `ga-fields` contains `ga-field` groups. Put a control and optional hint inside `ga-stack`. `ga-control` styles an input or a wrapper around an icon and native input. For a select with an internal arrow, let the select span the entire hit area. |
| Action | `ga-actions` groups `ga-button` controls. Use `data-size` sm/md/lg, `data-variant` primary/secondary/ghost/destructive, `data-icon-only` or `data-full`. Busy buttons must wrap visible text in a span, preserve a name, and guard repeat actions. See form.html. |
| Menu | Anchor `ga-menu` with `ga-item` children using `--ga-gap-overlay`. Set `data-over-ink` for busy backgrounds, `data-open="true"` and `data-above="true"` as needed. Implement placement, focus, hidden state, escape, selection and outside dismissal in the host. |
| Feedback | `ga-slot` contains `ga-bar`. Add `data-body` on the slot for a 24 px line. `ga-spin`, `ga-reveal` and `ga-route` opt into motion. Use the correct busy timing and status logic in code. |

## Acceptance checks

- At 390 px the [form reference](../assets/form.html) has 16 px page insets, a 358 × 260 panel, 16 px panel padding, and 326 × 44 controls. Height is 32 + 2 × (20 + 8 + 44) + 16 + 24 + 44. One line of helper text inside a control stack adds 24. Keep dimensions content-driven.
- At outer panel widths 479 and 480 check for 16 and 24 px inner padding respectively. Inspect the layout at 320, 390, 768 and 1440 px and with 200% text. Check long localized labels and text entry, overlay clipping, and local table scrolling.
- Verify actual loaded faces for “Save changes”, “Pengaturan”, “0O” and “1Il”. Check icons at 16/20/24 in light and dark, including inverse ink on primary controls. Verify all four accent pairs in both modes. Check critical contrast against the composite.
- Exercise Tab, Shift+Tab, Enter, Space, arrows, Escape, touch, rapid reactivation, failure/retry, and reduced motion as applicable. Verify no displacement when hovering, submitting, opening overlays or resolving skeletons.
