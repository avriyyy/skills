# Motion and state

Follow the original Actions & fields, Navigation & overlays, Feedback & data and Travel journal prototypes. Animate real changes without delaying the underlying action. All timings are in milliseconds.

| Curve | Value |
|---|---|
| Out | `cubic-bezier(.2,0,0,1)` |
| Return | `cubic-bezier(.2,.9,.3,1.15)` |
| In | `cubic-bezier(.4,0,1,1)` |

| Transition | Timing | Behavior |
|---|---|---|
| Precise pointer hover | 160 | Out, brighten the rim by about 8 alpha points without changing bounds |
| Press | 100 | Out, scale from center to .98. Keep the hit target stable |
| Release or cancel | 200 | Return to 1 with a slight overshoot |
| Menu or popover | 200 in, 120 out | Out from the trigger, opacity 0→1, offset 4→0, scale .98→1. Fade on exit. Reverse direction and transform origin when opening above |
| Dialog | 200 in, 120 out | Y 6→0, scale .985→1. Scrim fades in 160, example rgb(15 16 27 / 17%) |
| Toast | 200 in, 120 out | Y 6 and fade without reflow |
| Selection | 240 | Draw the tick once using its path length. Keep the slot still |
| Switch, chevron, tab underline | 200 | Translate thumb by 20, rotate chevron or grow ink from its leading edge. Track color takes 160 |
| Accordion | 200 | Grid row 0fr→1fr with min-height 0 inner wrapper and opacity over 160 |
| Page change | 320 | Out, crossfade and travel 8 px in navigation direction. Keep navigation stable and focus the new heading |
| Theme | 320 | Crossfade canvas layers while maintaining contrast. Selected swatch may scale .72→1 in 240 |
| Spinner / progress | 800 / 80 | Linear revolution during pending work or interpolation to actual progress |
| Reveal | 160 | Fade ready content into the reserved area |

## State sequence

1. Show hover only for capable pointers. Display focus immediately with a 2 px ring and 2 px offset. Use a two-tone ring on mixed backgrounds. Keep focus, hover, active, and disabled distinguishable.
2. On cancellation or rapid input, continue from the current position. Suppress disabled interactions and guard duplicate submissions. Keep pending control names, focus, and dimensions stable. On overlay exit, end interaction and accessibility exposure immediately, then finish the visual transition.
3. Reserve layout immediately. Delay skeleton display by 150 ms. Show content immediately if it arrives sooner. Match the final container, rows, icon slots and padding. Pulse fill from 8→12→8% primary ink in light or 12→16→12% in dark. Run two synchronized 1,600 ms cycles then hold. Use one aria-busy region and hide decorative bars from screen readers.
4. End busy on success or failure. Confirm success only once committed. Announce changes politely. Keep specific error text, user input and a retry path. Avoid duplicate announcements.
5. With `prefers-reduced-motion: reduce`, remove scaling, rotation, drawing, loops, smooth scrolling and travel. Use instant changes or a fade up to 100 ms. Ensure static loading remains meaningful and cleanup can complete without `animationend`. Use opaque surfaces for reduced transparency.
