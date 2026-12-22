# Glassart color reference

The original Wonder Color board and prototype accent picker supply the palette. The [49 source colors](../assets/tokens.json) retain their original paths, including aliases and eight-digit alpha. The [shadcn mapping](../assets/glassart.css) adapts those colors to product roles. The installed shadcn preset defines every non-color decision.

| Accent | Light pair | Dark pair |
|---|---|---|
| Sky | #C7E8F7 → #DCD5FA | #1C4054 → #393052 |
| Peach | #FFDBCA → #F5E7CF | #51363D → #433140 |
| Sage | #C9EADC → #DEEBC6 | #193E38 → #34422C |
| Mist | #E3E6EA → #EFEFF6 | #343943 → #212532 |

The light base is #F7F8FC and the dark base is #14161F. Sky pairs with the original Lilac token. Each other accent pairs with its soft variant. Keep one pair active. For a continuous page canvas use the optional 150° gradient with base at 8%, first color at 49%, second color at 76%, and base at 100%. Keep a solid background token for controls and popovers.

## Role mapping

| shadcn role | Glassart color |
|---|---|
| background / foreground | Mode base and black or white ink |
| primary / primary-foreground | Primary ink at 92% with inverse text and icons |
| secondary, muted, accent | First stop at 50%, second at 32%, first at 80%, respectively, each mixed with base |
| muted-foreground | Ink at 76% |
| border / input / ring | Divider ink at 14%, control boundary at 56%, full ink before preset opacity modifiers |
| card / sidebar | White or #090B13 fill at 24% / 64% |
| popover | White at 94% in light mode, solid #090B13 in dark mode |
| destructive, chart series, status | Retain existing semantic distinctions and test contrast |

Apply alpha to the surface color alone. For images or complex backgrounds use an opaque surface if text becomes difficult to read. Never add blur to compensate. Keep icon geometry and font settings untouched. Check the selected and hover treatments in context, especially when multiple translucent surfaces overlap.
