# Contextual typography, color and composition

Use this reference when creating a visual direction or reviewing whether an interface fits its brief. Start with audience, content, main action, session length, brand constraints and language. An industry name alone cannot select a system.

## Turn context into decisions

| Evidence from the brief | Decision to explore | Rendered check |
| --- | --- | --- |
| People compare many repeated values during long shifts | Quiet surfaces, predictable rows, tabular numerals and restrained status color | Can the user locate an exception without reading every row? |
| People evaluate a place or physical experience | Space for authentic imagery or an explicitly illustrative scene, readable story and visible next step | Can the user understand the offer and its practical details before acting? |
| Parents choose an activity for children | Expressive illustration with adult-readable logistics and form labels | Are age, time, price and registration easier to find than decoration? |
| People read long articles or instructions | Comfortable measure and hierarchy, stable navigation, few competing accents | Does a long title or Vietnamese paragraph remain comfortable at narrow width? |

These are hypotheses, not mandatory sector templates. A children's clinical app may need calm seriousness; an operational creative tool may legitimately use expressive color. State which evidence supports a departure.

## Typography decision record

Record family, role, weights actually used, source and license verification status, fallback, size/line-height, and representative content. Use Vietnamese strings such as “Nguyễn Thị Hường”, “Đổi lịch trải nghiệm” and actual long project labels when relevant. Inspect diacritics, clipping, line breaks and numeric alignment in the browser.

Distinguish font selection from font delivery. A computed `font-family` value only describes the requested stack. Inspect loaded FontFace entries or network resources and the rendered text. `document.fonts.check()` alone can succeed for fallback text and does not prove glyph coverage. If offline or blocked, keep the fallback usable and report the preferred font as unverified. Compare font load and fallback layout before claiming the pairing passed. For production, follow the project's font hosting and licensing conventions.

For Vietnamese typography, test precomposed accents and combined accents in rendered headings and paragraphs. On Chromium, `CSS.getPlatformFontsForNode` can identify per-run fallback that a computed style hides. Verify the loaded subset contains the needed Latin and Vietnamese glyphs, then inspect the actual line breaks and diacritic positioning at narrow widths.

## Palette as a hierarchy

Describe which large regions use canvas and surface colors, which action gets the accent, and how selection differs from success/error. Define text-on-accent explicitly. A pleasing swatch collection can still yield an unreadable button. Review actual button, badge, muted text, focus ring and placeholder pairs; check imagery/gradient text at its least favorable background. Never infer contrast from hex colors alone when transparency or compositing is involved.

Use status text or icons alongside color. Match visual emphasis to urgency: a reorder warning can be stronger than a decorative metric. Avoid making every panel an accent surface because the palette contains several colors. Any proposed area ratio is a composition aid, not a universal requirement.

## Composition and content stress

Sketch the primary reading and action order before styling. Compare alternatives with the same content when the choice matters: a lodging inquiry can sit beside room details or follow the story; a stock task can use rows or compact cards. Explain the scanning and mobile tradeoff, then implement one coherent direction.

Test at least one realistic long title, zero results, and the densest expected content in the affected flow. Preserve data needed for decisions on mobile; if a table needs local horizontal scrolling, make it discoverable and keep the page itself within the viewport. Do not replace an operational list with a marketing hero simply to make the screenshot impressive.

Across projects, compare structure as well as color. Changing fonts and accents on an identical hero/card/footer skeleton does not demonstrate contextual design. Look for justified differences in reading order, density, content grouping, illustration and action placement. Reuse shared patterns when tasks genuinely match.

## Review outcome

Record what fits the brief, what fails, and what remains unverified. Describe visual judgments as reviewer observations, not measured user preference. Apply corrections supported by the rendered result, then retest the affected flow. Keep design proposals separate from established brand rules.
