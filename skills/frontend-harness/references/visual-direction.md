# Visual direction and design systems

Read the relevant route, product intent, current styles, tokens and real content. Find the dominant task, the desired tone, and where users will see the design. Reuse approved brand choices and tested tokens for scoped improvements. For a new direction, derive a small set of design decisions from the audience, purpose, content, and reference evidence. Record why the chosen system suits this product and which parts adapt by surface.

## Typography

Define roles before picking families: display, heading, body, label, action, and numeric/data as needed. For each role define size, weight, line height and use. Choose families with appropriate tone and usable weights. Rendering on Vietnamese UI must support the actual labels and names, including stacked diacritics. Use tabular numerals when comparing values benefits, inspect narrow-screen text wrapping and zoom, and choose a compatible fallback. Verify font file source, licensing and available styles; use project conventions for delivery and loading.

## Colors and distribution

Choose a base for the expected reading and work session. Map primitive values to roles such as canvas, surface, elevated surface, primary/secondary text, border, action, selection, focus, success, warning and error. Derive theme and interaction roles as needed instead of introducing new literal colors throughout components.

Show the distribution on representative screens: identify the surfaces that occupy most of the area, areas or elements that carry secondary emphasis, and the specific points where accent attracts attention. A dashboard can put stronger colors in charts or status signals while keeping repeated controls readable. A campaign can apply color more broadly when that supports the story and maintains legibility. Ratios or palette generators can help compare alternatives; the actual UI and its hierarchy determine the balance.

Check actual foreground/background pairs, including text on imagery, focus and hover, filled controls, disabled readability where relevant, and error or selection states. Preserve clear text labels, symbols or patterns when color distinguishes meaning. In charts, check separation between series and readability under relevant accessibility conditions.

## Composition and tokens

Plan around content priority, body width, grouping, alignment, gap rhythm, scanning and changes in density across viewports. Describe how the composition reflows when text expands or content is missing. Inspect a real screen at representative sizes before locking the system. Define tokens for reusable roles and spacing, then express how components and states consume them. Use the repository's styling and token conventions.

Capture accepted decisions in the existing design system or in a project-level design document when that would be useful. Record typography, role-based palette, layout rules and surface variants. Keep proposals as proposals until accepted or intentionally implemented. Reuse verified source references selectively, including an available local design library when relevant. A new project can develop a different system from existing work even in the same domain.
