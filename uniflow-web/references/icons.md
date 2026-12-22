# Glassflow UI icon catalog

Use Astryx Icon with the exact key below. The [theme registry](../assets/glassflow-icons.ts) covers the 30 built-in IconName entries in Astryx core 0.7.33. The extra ga: keys keep product icons separate. Optional third-party sets have their own names.

| Purpose | Keys |
|---|---|
| Navigation | chevronDown, chevronLeft, chevronRight, chevronsLeft, chevronsRight, externalLink, menu |
| Sort and layout | arrowDown, arrowUp, arrowsUpDown, drag, funnel, viewColumns |
| Feedback | check, checkDouble, error, info, success, warning |
| Actions | close, copy, eyeSlash, microphone, moreHorizontal, search, stop, upload, wrench |
| Scheduling | calendar, clock |
| Glassflow UI extras | ga:alert, ga:book, ga:edit, ga:home, ga:moon, ga:pen, ga:plus, ga:save, ga:spinner, ga:sun |

Use the Astryx size prop. Let strokes inherit currentColor. Keep decorative glyphs hidden from assistive technology and label the enclosing control. Pair status icons with text. Use ga:save for bookmarking, check for confirmation and ga:spinner only for pending work.

## Maintain the artwork

The [SVG sources](../assets/icons/) use kebab-case filenames. Strip ga: for extras. The original names for chevronDown, chevronLeft, chevronRight and check are down.svg, left.svg, right.svg and tick.svg respectively.

Draw on a 24 × 24 viewBox with optical padding, a single unfilled path, rounded caps and joins, and a roughly 2-unit stroke. Use subtle irregular curves and small asymmetries. Check recognizability beside search and close at the smallest control size. Avoid mixing unrelated icon styles.

After editing SVGs, run `python3 scripts/build-icons.py` from the skill root. Update the extra set for new namespaced icons. Type-check the generated file against the target Astryx version to detect missing or renamed keys. Inspect the rendered paths and update this catalog.
