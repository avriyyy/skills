# Visual Direction

Run this stage after product brainstorming and before closing the brief for a new site or redesign. For a scoped change, preserve the current direction unless the task calls for a new one. Keep planning requests at the brief stage.

## Let the user steer

Read the user's words, brand assets, screenshots and current UI first. Carry forward all settled choices. “You decide”, “bebas” and “surprise me” delegate the relevant decisions. When the user delegates everything, select a coherent direction, explain it briefly and proceed within scope. If only the palette is delegated, preserve their other instructions.

Use the [discovery question protocol](discovery.md) in the user's language. Ask through the host's native question tool, falling back to numbered chat choices. Ask only about open decisions. Keep each round short, then wait. Users may answer **any question in their own words**, combine ideas, provide a reference or delegate. Use the host's built-in free-text entry when available. Otherwise offer a custom reply path in chat. Never force a preset or duplicate the host's Other field.

### Round one — palette

Use the host question tool to ask which gradient accents the finished site should offer. Unless already decided, explicitly include **Apply all** (Indonesian **Terapkan semuanya**) alongside Sky, Peach, Sage and Mist. Explain that Apply all gives visitors four switchable gradients. If the tool limits choices, keep Apply all in the first round with a recommended preset and “More palettes”. Offer remaining presets in the follow-up. Preserve free text and delegation.

> Aksen gradasi apa yang kamu mau? Pilih Sky, Peach, Sage, Mist, atau Terapkan semuanya agar pengunjung bisa mengganti aksen di navbar. Kamu juga bisa mengetik tema sendiri atau bilang “bebas”.

- **Apply all** enables the [four-sector accent switch](web.md#theme-control). Show one active gradient at a time, starting with Sky unless specified.
- **Single preset or custom** keeps that palette fixed. Retain the circular light/dark toggle without the accent fan.
- **Surprise me** delegates the decision. Never interpret it as a request to enable all accents automatically.

### Round two — composition and imagery

Offer two or three layouts tied to the actual content. For a planner, a centered headline above a live demo lets visitors try it immediately. A split layout gives explanatory copy more space. For a dashboard, prioritize the working surface over a marketing hero.

Ask which visual treatment supports the message. Options may include product UI alone, original SVG line art, generated illustration, supplied photography or no imagery. Ask about subject, style or cropping only if unresolved. Never reuse an example landscape by default.

### Round three — typography and motion

Where these choices matter, propose a paired direction such as Patrick Hand headings with Nunito Sans body and subtle Astryx feedback. Offer a more formal type treatment, brand fonts, user-defined choices or minimal motion. Keep legibility, keyboard focus and reduced motion support regardless of preference. Skip this round when covered by the brand or delegated.

## Translate the direction into work

Include a compact visual brief with palette, layout, focal point, artwork source and placement, typography, motion and mobile adaptation in the existing product recap. Use one confirmation for the combined brief. A request for a custom theme overrides the corresponding defaults in [foundations](foundations.md) and [UI quality](ui-quality.md).

- **Custom theme.** Preserve the user's actual color intent. Define a named selector after the bundled stylesheet in the project, map both accent stops and adapt surface and ink roles when necessary. Check text, controls, focus and status contrast on the final composite. For example, a request for midnight violet could start with these project-local values.

```css
html[data-glassart="midnight-violet"] {
  --ga-a: light-dark(#ded6ff, #282047);
  --ga-b: light-dark(#c3def4, #19384c);
}
```

- **SVG.** Draw original paths in a responsive viewBox. Separate layers for depth, reserve quiet space behind text and keep strokes consistent with Glassart icons. Use deterministic geometry, optimize repeated shapes and inspect mobile crops. Hide decorative artwork from assistive technology and provide a text alternative for meaningful imagery.
- **Image generation.** Use the available image tool when appropriate and authorized. Describe the subject, composition, medium, palette, lighting, aspect ratio, focal point and text-safe area. Keep UI copy and buttons in HTML. Inspect the result, export responsive assets and reserve dimensions. If generation is unavailable, offer an SVG, supplied asset or image-free treatment. Do not claim an image was generated.
- **Motion.** Use interaction feedback with a purpose. Keep content usable without animation. Provide a static reduced-motion state for added movement.

Inspect the rendered page on narrow and wide screens. Check for clipped artwork, unreadable overlays, font fallback and layout shift. Verify the main action remains reachable with images disabled.
