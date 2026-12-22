---
name: glassart-ui
description: Design, implement, or review user interfaces using the Glassart design system. Use when a user asks for Glassart, its Wonder components, or a faithful Glassart restyle with translucent surfaces, monochrome line art, handwritten headings, responsive controls, and motion.
---

# Glassart UI

Apply **Glassart Design System · Components** to the requested product. Preserve the user's language, brand, content, framework, and working flows. Keep examples local to the task. The reference journal, its artwork, and the component gallery illustrate the system. Only reproduce those layouts when requested.

## Choose the right reference

1. Identify the user's main task, the primary action, and the states the product needs. Check for existing Glassart tokens and components before adding another implementation.
2. Read [Foundations](references/foundations.md). Inspect the relevant Wonder boards when visual comparison is available. Start with [01 Color](references/boards/01.jpg), [02 Typography & icons](references/boards/02.jpg), and [03 Spacing & radii](references/boards/03.jpg). Take measurements from tokens and specs. Board images are scaled previews.
3. Pick the relevant family in [Component recipes](references/components.md). Match the source board, supported variants, size, and role. Look up individual names and properties in [the 44 masters](references/masters.json) by `codeName`. For a new pattern, combine the nearest primitives and preserve their roles.
4. For interactions, read [Motion and state](references/motion.md). For web work, follow [Web integration and checks](references/web.md). Use [the stylesheet](assets/glassart.css) or map equivalent roles into the project's existing styling system. For other platforms, use [the full token set](assets/tokens.json) and [original icons](assets/icons/). All required references work offline.

## Preserve the visual signature

- Let color live in the canvas, glass, and restrained surface accents. Use black or white ink for text, icons, outlines, and illustrations. Establish hierarchy with whitespace, fine dividers, and one primary action per group.
- Use Patrick Hand 400 for headings and short action labels. Set reading text, navigation, input values, and data in Nunito Sans 400/600. Load the real fonts. Avoid synthetic bold, emoji icons, and gradient text.
- Start with Sky. Keep the product's mode preference or follow the OS with a light fallback. Mode and accent are independent. If the brief includes theme controls, offer Sky, Peach, Sage, and Mist in one accessible picker and keep the mode switch separate.
- Group related content on glass. Keep nested controls crisp and flat. Let titles, paragraphs, and lists sit directly on a quiet canvas where possible. Limit shadows to surfaces that need depth.
- Use the 4 px spacing scale. Start with 44 px controls, 12 px control corners, and 20 px panels. Use viewport width for the page and container width for panel padding. Keep geometry stable across themes and states.
- Wire controls to real product behavior. Include keyboard focus, restrained press and release feedback, anchored menus, and loading placeholders that reserve the final layout. Respect reduced motion and transparency.

## Match the deliverable

**Product UI.** Use the [light](references/boards/light.jpg), [dark](references/boards/dark.jpg), [tablet](references/boards/tablet.jpg), and [desktop](references/boards/desktop.jpg) screens to study composition. Choose a contextual line drawing only when it clarifies the task. Preserve space for actual content in dense tools.

**Component documentation.** Use the static board layout for a style guide or the gallery recipe in Foundations for interactive previews. Keep catalog tabs, labels, zoom controls, and demo-only sizing in the catalog.

**Review.** Compare the actual rendering with the relevant boards. Report each material difference with the observed value, target, and smallest effective fix. For a review-only request, leave files unchanged.

## Verify before handing off

Check rendered fonts, spacing, glass depth, alignment, focus, and motion against the chosen boards. Test long labels, touch, dark mode, loading, errors, and reduced motion where relevant. Use the [acceptance checks](references/web.md#acceptance-checks) for web UI. Distinguish verified behavior from untested details. A successful build alone cannot establish visual fidelity.
