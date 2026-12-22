# Glassart foundations

The primary reference is [Glassart Design System · Components](https://app.wonder.so/avriyyy/files/01a29c5d-deac-7ce7-b27a-79761681eb33/branches/main/pages/88cfc569-4583-5464-8fe5-1ba0f417867c). Use its nine boards and component masters for visual roles and dimensions. Follow the interactive prototypes for behavior. [Visual Exploration](https://app.wonder.so/avriyyy/files/01a29c5d-deac-7ce7-b27a-79761681eb33/branches/main/pages/01a29c5d-deb0-71ca-8992-f7bebd500091) illustrates page composition. Product content determines the final layout.

[Token data](../assets/tokens.json) preserves 121 variables with resolved values and 32 `aliasOf` references. [CSS variables](../assets/tokens.css) retain those dependencies. For example, `ga/button/md/padding-x` → `ga/inset/control/md` → `ga/space/4` → 16 px. Keep semantic references intact even when two roles share a value. The effect recipes, breakpoints, and motion timings supplement the exported variables.

## 01 · Color

[Color board](boards/01.jpg). Choose one accent and one mode. The original prototype pairs Sky with Lilac. The other three accents pair with their respective `-soft` tokens.

| Role | Light | Dark |
|---|---|---|
| Base | #F7F8FC | #14161F |
| Sky | #C7E8F7 → #DCD5FA | #1C4054 → #393052 |
| Peach | #FFDBCA → #F5E7CF | #51363D → #433140 |
| Sage | #C9EADC → #DEEBC6 | #193E38 → #34422C |
| Mist | #E3E6EA → #EFEFF6 | #343943 → #212532 |
| Solid glass | #FFFFFF | #090B13 |
| Primary / inverse ink | #000000 / #FFFFFF | #FFFFFF / #000000 |

- Components boards use a 145° linear gradient from base at 0% through Sky at 48% to Lilac at 100%. The mobile product canvas uses 150°, base at 8%, first accent at 49%, second at 76%, base at 100%. Keep a continuous canvas behind related sections. Switch both stops together.
- Use primary ink at 100%, secondary at 76%, muted at 68%, boundary at 56%, divider at 14%, action at 92%. Reserve 40% ink for disabled content. Apply alpha to the fill or individual ink layer. Inverse ink stays legible on primary buttons and spinners. Use the eight-digit values in the tokens for exact alpha.
- Use boundary ink for functional input edges and divider ink for quiet separators. Check contrast against the actual composite at both gradient extremes. Target 4.5:1 for active text and 3:1 for meaningful icons, borders and focus. Increase material opacity, then use solid if needed. Include a symbol and readable copy for success, warnings, and errors.
- In a product theme menu, pair swatches with names and a selected check. Persist explicit choices when the product supports preferences. Apply before first paint and propagate to portals, drawers, and dialogs.

### Glass and depth

| Surface | Fill alpha | Backdrop blur, px | White rim, light / dark | Typical use |
|---|---:|---:|---|---|
| Clear | 8% | 8 | 32% / 10% | Quiet toolbar |
| Frosted | 24% | 16 | 56% / 16% | Card, sidebar, navbar, tabs |
| Elevated | 40% | 24 | 64% / 20% | Popover, toast, menu |
| Thick | 64% | 32 | 72% / 24% | Dialog, drawer |
| Solid | 100% | 0 | 0 / 0 | Busy backdrop, reduced transparency, no blur support |

Use a 1 px inset rim. Blur the backdrop and keep children sharp. Secondary buttons, ghost buttons, and inputs borrow frosted or clear fill without another blur. Over text, use the light `glass/menu-over-ink` fill #FFFFFFF0 or dark solid at 94%, with 24 px blur. See [open menu](boards/menu.jpg).

| Elevation | x / y / blur / spread in px | Black alpha, light / dark |
|---|---|---|
| Flat | 0 / 0 / 0 / 0 | 0 / 0 |
| Panel | 0 / 4 / 16 / 0 | 6% / 16% |
| Menu | 0 / 8 / 24 / 0 | 10% / 24% |
| Dialog | 0 / 16 / 48 / 0 | 14% / 32% |

## 02 · Typography & icons

[Typography & icons board](boards/02.jpg). Sizes are font size / line height in px at 100%. Use zero tracking. Align reading text to the start and center short actions. Preserve zoom and text scaling.

| Role | Font | Weight | Size / line |
|---|---|---:|---|
| Display | Patrick Hand | 400 | 40 / 48 |
| Title | Patrick Hand | 400 | 32 / 40 |
| Heading | Patrick Hand | 400 | 24 / 32 |
| Body | Nunito Sans | 400 | 16 / 24 |
| Label | Nunito Sans | 600 | 14 / 20 |
| Hint | Nunito Sans | 400 | 14 / 20 |
| Control sm, md, lg | Nunito Sans | 600 | 14 / 20, 16 / 20, 18 / 24 |
| Action sm, md, lg | Patrick Hand | 400 | 16 / 20, 18 / 20, 20 / 24 |

Use control typography for values, choices, menus and dense actions. Use action typography for short button labels like “Save”. Keep email, prices, table cells, long prose, and technical values in Nunito Sans. Latin font files and licenses are in `assets/fonts/`. Supply additional script coverage for local languages where necessary.

**Icons.** Inline the [source SVGs](../assets/icons/). Preserve the 24 × 24 viewBox, stroke width 2, `currentColor`, round caps and joins, and unfilled paths. Use 16/20/24 px frames. For missing icons, draw within roughly 20 × 20 on the 24-unit frame, allow up to 2 px optical correction inside it, and simplify small details. Preserve slight hand-drawn irregularities. A repeated action keeps the same symbol.

| Purpose | SVG basenames |
|---|---|
| Navigation | home, left, right, down, close |
| Actions | plus, edit, save, search, tick |
| Status | alert, spinner |
| Mode | sun, moon |
| Identity and content | pen, book |

Hide decorative icons next to text from assistive technology. Give icon-only controls an action name. Use open linework, rounded strokes, and monochrome ink for contextual illustrations. Choose a subject that explains the task. Keep it subordinate to content and adapt detail for the dark canvas.

## 03 · Spacing & radii

[Spacing board](boards/03.jpg). The `space` index is a multiple of 4 px. Use indices 0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 16 for 0, 4, 8, 12, 16, 20, 24, 32, 40, 48, 64 px. The parent owns gaps. Each child owns its padding. Remove a missing slot's gap. Measure frames including transparent space and exclude shadows and focus rings.

| Relationship | Gap or inset in px |
|---|---:|
| Hint, title to description, inside menu edge | 4 |
| Icon to text, label to control, adjacent actions, trigger to overlay | 8 |
| Between complete fields, compact panel inset | 16 |
| Between panel blocks, fields to actions, regular panel inset | 24 |

| Size | Min height | X / Y per side | Icon | Radius | Line height |
|---|---:|---|---:|---:|---:|
| sm | 36 | 12 / 8 | 16 | 8 | 20 |
| md | 44 | 16 / 12 | 20 | 12 | 20 |
| lg | 48 | 20 / 12 | 24 | 16 | 24 |

Default to md. Use sm for precise pointers and md/lg for touch targets of at least 44 × 44. Let wrapped labels increase the height. Radius is 16 for menus, 12 for items and 20 for panels. Reserve fully round shapes for avatars, thumbs, icon buttons, badges and tags.

| Viewport | Columns | Side inset | Gutter | Section gap |
|---|---:|---:|---:|---:|
| <768 | 4 | 16 | 16 | 32 |
| 768–1023 | 8 | 24 | 24 | 40 |
| ≥1024 | 12 | 32 | 24 | 48 |

Center the content at up to 1200 px. Apply the page inset once. **Panel width** controls inner padding, 16 below 480 and 24 from 480, even inside a desktop sidebar. Stack actions in reading order when needed. Use a wider split layout where the second area helps the task.

### Component documentation only

The reference boards are 1040 px wide with 48 px insets, a display title, a small secondary line, Glassart identity at the right, and thin dividers. Interactive galleries use a neutral shell with separate preview blocks. Each block uses a 135° gradient from accent A mixed 82% with base to B mixed 74% with base, a 160° frosted highlight fading out at 65%, radius 20 and an inset rim. Center the demo and place its caption and expand action underneath. Use two columns when space permits, one at container widths ≤900 in the original gallery. Span wide components across the grid. Only the four-button gallery example uses 40 px height, 16 px horizontal padding, 12 px gaps, and Patrick Hand 19 without icons. Destructive uses 78% Peach mixed with inverse, primary ink and a divider border. Use board 04 master sizes for product controls.
