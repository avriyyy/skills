# Glassflow UI foundations

The original Wonder Color board and prototype accent picker supply the palette. The [49 source colors](../assets/tokens.json) retain their original paths, including aliases and eight-digit alpha. The [Astryx mapping](../assets/glassflow.css) applies them to Neutral theme roles.

| Accent | Light pair | Dark pair |
|---|---|---|
| Sky | #C7E8F7 → #DCD5FA | #1C4054 → #393052 |
| Peach | #FFDBCA → #F5E7CF | #51363D → #433140 |
| Sage | #C9EADC → #DEEBC6 | #193E38 → #34422C |
| Mist | #E3E6EA → #EFEFF6 | #343943 → #212532 |

The light base is #F7F8FC and the dark base is #14161F. Sky pairs with the original Lilac token. Each other accent pairs with its soft variant. Keep one pair active. For a continuous page canvas use the optional 150° gradient with base at 8%, first color at 49%, second color at 76%, and base at 100%. Keep a solid background token for controls and popovers.

## Role mapping

| Astryx role | Glassflow UI value |
|---|---|
| background-body, background-surface | Mode base |
| text-primary, text-secondary | Black or white ink at 100% and 76% |
| accent, on-accent | Action ink at 92% and inverse text |
| neutral, background-muted, accent-muted | First stop at 50%, second at 32%, first at 80%, each mixed with base |
| border, border-control | Divider ink at 14%, control ink at 56% |
| background-card | Frosted white or #090B13 at 24% |
| background-popover | White at 94% or solid #090B13 |

Retain semantic status and chart colors. Test actual composites, especially menus over text. Use opaque surfaces where contrast needs it.

## Type

Use the bundled Latin WOFF2 files with their OFL licenses. Keep system fallbacks for missing glyphs. Preserve Astryx sizes, line heights and responsive behavior.

- Patrick Hand 400 for headings and short button labels. Keep actions concise and use sentence case.
- Nunito Sans 400 for body copy, inputs, descriptions and metadata. Use 600 for emphasis, labels and selected text.
- Check ascenders, descenders and wrapping at 200% zoom. Allow text to grow before changing the scale.

## Compact web scale

For new web layouts use the compact Uniflowly scale, approximately 20% smaller than the original spacious layout. These are final sizes. Never reduce them again on subsequent passes. Respect existing design systems and explicit requests. Use component size variants and responsive sizing rather than CSS zoom or transform scaling.

| Element | Desktop | Small screens |
|---|---|---|
| Sticky navbar height | 70px | 58px |
| Anchor offset including gap | 86px | 74px |
| Brand text | 27px | 21px |
| Container | max 928px, 88% width | 91% width |
| Hero heading | clamp(48px, 5.68vw, 82px) | 12vw with readable limits |
| Section heading | clamp(30px, 3.44vw, 50px) | 30–38px |
| Body / intro | 14px / 16px | 15px / 15–16px |
| Card padding / grid gap | 26px / 16px | 20px / 16px |

Keep field text legible, allow text zoom and give touch controls about 44px of usable space when possible. Check dense screens and long labels before adjusting.
