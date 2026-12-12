# Visual direction and design systems

Read the relevant route, product intent, current styles, tokens and real content. Find the dominant task, the desired tone, and where users will see the design. Reuse approved brand choices and tested tokens for scoped improvements. For a new direction, derive a small set of design decisions from the audience, purpose, content, and reference evidence. Record why the chosen system suits this product and which parts adapt by surface.

## Compare directions with the project

For a new visual system or a review of domain fit, read [Contextual design](contextual-design.md) for the decision record, font-delivery checks and content stress cases.

If the brief leaves the direction open, prepare a representative slice with real labels, controls and data. Compare two plausible compositions when their tradeoffs matter. Use the same content and actions in each. On a marketing page, compare where the story and main action land. In an operational interface, compare scan paths, state distinction and the work required to finish the main task. Choose a direction from those observations and the brief.

Read the bundled [design direction examples](../data/design-directions.json) when a concrete starting point helps. With the optional CLI, use `frontend-harness catalog --surface product-ui` or the surface selected for the task. Each example includes a layout decision, font roles, color roles and a description of their distribution. Compare the example's context with the actual brief before adopting any of its choices. Follow the project's existing typography or approved palette when it fits. The catalog supplies font source links and text-pair contrast on opaque colors. Check loaded font files, all text scripts in the UI, and composition-specific colors and states in the actual render.

For a new or changed design document, record the screen's job and audience, type roles with example labels, palette and its intended visual distribution, layout at representative widths, and component states. Include a short reason for each decision so another agent can extend the system. Mark open decisions and include available preview evidence.

## Typography

Define roles before picking families: display, heading, body, label, action, and numeric/data as needed. For each role define size, weight, line height and use. Choose families with appropriate tone and usable weights. Rendering on Vietnamese UI must support the actual labels and names, including stacked diacritics. Use tabular numerals when comparing values benefits, inspect narrow-screen text wrapping and zoom, and choose a compatible fallback. Verify font file source, licensing and available styles; use project conventions for delivery and loading.

## Colors and distribution

Choose a base for the expected reading and work session. Map primitive values to roles such as canvas, surface, elevated surface, primary/secondary text, border, action, selection, focus, success, warning and error. Derive theme and interaction roles as needed instead of introducing new literal colors throughout components.

Show the distribution on representative screens: identify the surfaces that occupy most of the area, areas or elements that carry secondary emphasis, and the specific points where accent attracts attention. A dashboard can put stronger colors in charts or status signals while keeping repeated controls readable. A campaign can apply color more broadly when that supports the story and maintains legibility. Ratios or palette generators can help compare alternatives; the actual UI and its hierarchy determine the balance.

Check actual foreground/background pairs, including text on imagery, focus and hover, filled controls, disabled readability where relevant, and error or selection states. Preserve clear text labels, symbols or patterns when color distinguishes meaning. In charts, check separation between series and readability under relevant accessibility conditions.

## Composition and tokens

Plan around content priority, body width, grouping, alignment, gap rhythm, scanning and changes in density across viewports. Describe how the composition reflows when text expands or content is missing. Inspect a real screen at representative sizes before locking the system. Define tokens for reusable roles and spacing, then express how components and states consume them. Use the repository's styling and token conventions.

Capture accepted decisions in the existing design system or in a project-level design document when that would be useful. Record typography, role-based palette, layout rules and surface variants. Keep proposals as proposals until accepted or intentionally implemented. Reuse verified source references selectively, including an available local design library when relevant. A new project can develop a different system from existing work even in the same domain.

When the catalog has no suitable direction, follow [Library growth](library-growth.md) to create, test and save a reusable original entry. Read the configured shared library alongside bundled examples; do not change the project's requirements to fit the catalog.
