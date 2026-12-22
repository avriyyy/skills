# Components 04–09

Find exact names, properties, variant values and authored states in the [44 master definitions](masters.json). Search by `codeName`. Board images show visual relationships. The behavior below translates them into working controls. Measurements are in px. Example widths describe proportions, so adapt them to the available space.

## 04 · Actions & selection

[Actions board](boards/04.jpg) · [Motion and states](motion.md)

| Master | Implementation |
|---|---|
| Button | Primary uses ink/action at 92% with inverse text and icon. Secondary uses frosted with a 1 px boundary. Ghost uses clear with no border. Default md is 44 high with radius 12, X 16, gap 8, icon 20, Patrick Hand 18/20. Drop the empty slot for text-only actions. |
| Icon Button | Circle 44, icon 20, primary ink and a fine outline. Name the action for assistive technology. Use the source sun/moon pair. |
| Floating Action Button | Circle 56, inverse plus 24, action fill, panel shadow. Use for one persistent contextual action. Keep the final list item and focus ring clear of the button. |
| Checkbox | Square 20, radius 6, boundary edge. Checked uses action fill and inverse tick 16. Allow independent choices. Make the label clickable. |
| Radio | Ring 20, inner dot 12. One value per group. Use a fieldset and legend. |
| Switch | Track 44 × 24, thumb 20, inset 2, travel 20. Active track uses action ink. Apply immediately and keep the label stable. |
| Slider | Hit area 44, track 4, solid thumb 20 with boundary. Derive fill, label and accessible value from the same state. Support arrows, Home, End and touch. |
| Button Group | Gap 8. Pair ghost Cancel with primary Save. Keep order stable when wrapping or stacking. |
| Search Field | Input md with search icon 20 and accessible name. Support clear and distinguish loading, no matches and failure. |

## 05 · Fields & menus

[Fields board](boards/05.jpg) · [Open menu](boards/menu.jpg)

| Master | Implementation |
|---|---|
| Input | Full width, frosted fill, inset boundary 1, value Nunito Sans 600 16/20, optional icon 20. Allow native single-line scrolling. |
| Textarea | Example height 112, padding 16, radius 12. Body 16/24 with wrapping and room to grow. |
| Select | Place value at the start and down icon at the end. Reserve space for the indicator. Reveal truncated values in full on open. |
| Field | Label 14/20 semibold → 8 → control → 4 → hint 14/20 regular. Pair an alert icon with specific recovery text, aria-describedby and aria-invalid on error. Remove empty hint slots. |
| Menu Item | Min 44, X/Y 12, radius 12, gap 8. Reserve a trailing tick slot of 20. Distinguish temporary focus from a committed choice. |
| Dropdown | Gap 8 from trigger. Menu radius 16, inset 4, item gap 0. Example outer width 334 for items of 326. Flip above or shift within edges, cap height and allow scrolling. Use the over-ink surface over text. |
| Form Skeleton | Reuse field geometry, icon slots and action positions. Announce the busy region once. |

Prefer native select when practical. Use a listbox for values, a menu for commands, a disclosure for an expandable region. Keep aria-expanded, aria-controls and focus synchronized. Support arrows, Home/End, Enter/Space and Escape. Restore focus on cancel, let Tab leave, and let an outside click focus its intended target. Keep ordinary navigation links as links.

## 06 · Navigation

[Navigation board](boards/06.jpg)

| Master | Implementation |
|---|---|
| Navbar | Frosted shell, radius 20, Y 12/X 16. Identity at the start, actions at the end. Collapse before labels collide. Keep the shell still during transitions. |
| Tabs | Frosted container radius 16, inset 4. Label the tablist and connect each tab with a panel. |
| Tab | Height 44, radius 12. Active uses thick fill with an ink cue. Use aria-selected, roving focus, arrows and Home/End. |
| Breadcrumb | Gap 8, home icon and decorative right chevrons. Link ancestors, mark the current page, collapse middle items if necessary. |
| Sidebar | Example 252, padding and gap 16, frosted radius 20. Adapt to a drawer when narrow. |
| Navigation Item | Example 220 × 44, X 16, gap 8, icon 20. Keep a visible active indicator and aria-current. |
| Pagination | Controls 44, gap 8, radius 12. Current page uses action/inverse, others thick. Label page numbers, disable boundaries and retain focus during refresh. |

## 07 · Surfaces & overlays

[Surfaces board](boards/07.jpg)

| Master | Implementation |
|---|---|
| Card | Frosted, inset rim, panel shadow, radius 20. Example width 380. Use container padding. Space header, body and actions by 24. |
| Dialog | Thick, dialog elevation, radius 20. Example 380. Provide title, scrollable content, named close button, initial focus, focus containment, Escape, and return to trigger. |
| Drawer | Side panel, thick, example 320, radius 20. Respect safe areas. Use modal focus behavior if blocking the page. |
| Popover | Elevated, radius 16, example 300, inset 16 and gap 12. Anchor near the trigger and adjust placement at edges. |
| Accordion | Frosted, radius 20, inset 16, gap 8. Toggle via a heading button with aria-expanded. Animate the chevron with disclosure state. |
| Tooltip | Action background, inverse text, radius 8, Y 8/X 12. Open on hover and focus. Escape dismisses. Keep required instructions visible. |
| Divider | Line 1 in divider ink. Use separator semantics only for a meaningful boundary. |

## 08 · Feedback & loading

[Feedback board](boards/08.jpg) · [Loading frame](boards/loading.jpg)

| Master | Implementation |
|---|---|
| Alert | Alert icon, specific text, gap 12, padding 16. Keep actionable issues visible until resolved. |
| Empty State | Illustration slot 200 × 96, gap 16, one relevant action. Distinguish first use from an empty search. |
| Loading Button | Keep dimensions and accessible name. Use a fixed spinner slot and prevent duplicate actions. |
| Progress | Label, percentage and track 8 with gap 8. Drive visual and accessible values from one number. Use indeterminate feedback for unknown durations. |
| Skeleton | Bar 12 in line box 20, or 16 in 24. Match the expected lengths and line count. |
| Spinner | Spinner 24 alone or 20 inside md controls. Include accessible status text. |
| Status Message | Tick or alert, gap 8. Announce the change near the trigger without moving focus. |
| Toast | Elevated, radius 12, padding 16, gap 12. Example 380. Keep away from edges and focused controls. Provide a persistent recovery path for errors. |

## 09 · Data display

[Data board](boards/09.jpg)

| Master | Implementation |
|---|---|
| Avatar | Circle 44 with thick glass. Fall back to initials. Avoid announcing adjacent names twice. |
| Badge | Pill Y 4/X 12 with action/inverse or outline. Map Wonder's `style2` to a public `variant`. Include meaningful text. |
| Tag | Thick pill, Y 4/X 12, gap 8, close icon 16. Name the specific removal action. Restore focus after removal. |
| List Item | Padding 16, flexible content, trailing action. Pair the save symbol with pressed state. |
| Table | Frosted panel, inset 16. Use real headers. Keep essential columns and use local horizontal scrolling if needed. |
| Table Row | Reference height 52, X 16/Y 4, thin divider. Grow with content. Align numeric values to the end using tabular Nunito Sans. |
