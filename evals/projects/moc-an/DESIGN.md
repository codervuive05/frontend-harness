# Mộc An prototype

## Brief and truth

Vietnamese marketing surface for couples considering a quiet two-night mountain stay. The primary task is to compare two room concepts, choose one, and prepare a date inquiry. All property descriptions, rates, inclusions, accessibility details and illustrations are invented demo fixtures, visibly disclosed. No reviews, availability, certifications, real address, payment or booking claim. There is no backend, persistence or external request.

Open `index.html` directly in a browser. No installation or dependencies are needed for the product. Alternatively run `python -m http.server 8374 --bind 127.0.0.1` in this folder. Automated verification requires the existing Python Playwright installation and Chrome; it is not a runtime dependency.

## Implemented direction

The page uses an editorial, unhurried composition: oversized Vietnamese serif headline, a bespoke flat mountain illustration, then two equally weighted room choices. A more transactional compact search-first composition was considered but not rendered; it would imply live inventory without evidence. The inquiry CTA remains in the mobile header so the longer story can be skipped. No comparative visual experiment was performed.

Typography is system Georgia / Times New Roman for display and headings, with Arial / sans-serif for body, controls and numbers. No fonts are copied, redistributed or fetched; the OS supplies licensed installed fonts. Display is 42–74px, section heading 35–52px, room headings 27px, body 16px/1.65, labels 12px. A serif supports the slower reading rhythm while sans labels keep the inquiry easy to scan. Vietnamese words and diacritics were inspected in the Chrome screenshots. Rendering may differ with installed fallback fonts; cross-platform glyph fidelity is unverified.

The warm canvas `#f5f2e9` occupies most of the page; sage `#e5e9dc` groups the suggested itinerary and successful inquiry; deep green `#263e32` anchors type, header notice and dark action blocks. Amber is restricted to the illustrated sun and focus ring, keeping attention on a small number of dark calls to action. Muted text uses `#586354`; error uses `#9b3022` together with written messages and `aria-invalid`. Core roles are CSS custom properties. Illustration colors remain local to the art. No gradients are used as page decoration; the CSS room scenes use geometric gradients as explicitly labeled illustration.

Desktop is a split hero and two-column room comparison, with paired explanatory text/form. At 760px these become a single natural reading column; date controls also stack. Page padding is 24px minimum, expanding to 88px. The two room scenes intentionally differ in materials and window/view arrangement. Images are inline SVG/CSS and work offline. These are conceptual illustrations, not property photography.

## Interaction contract

- Native links, buttons, select, date field and labeled text inputs retain keyboard behavior. Skip link and focus rings are provided. Room buttons select the corresponding option, move to the inquiry and focus the date.
- Stay is fixed at two people and two nights. Checkout is calculated using local calendar dates. Past dates, empty names and invalid emails produce inline errors associated through `aria-describedby`; the first invalid field receives focus.
- Valid submission creates a local summary and focuses its status region. It explicitly says nothing was sent or reserved. Editing hides stale success. Reload removes all entered information. The form has no simulated loading because there is no asynchronous operation.
- Smooth anchor motion respects reduced motion. There are no animation-dependent controls or custom popup traps.

## Verification evidence — 2026-12-12

Entry: standalone `index.html` via file URL in isolated installed Chrome, driven by Python Playwright. `python verify.py` passed. See `verification.json`, `desktop.png` (1440px), `mobile.png` (390px), and `success.png`.

Passed: no horizontal overflow at 1440, 390 or 320px; room choice synchronization; blank submit and focus; past date and invalid email rejection; keyboard Enter submission; local success and focus; stale-success dismissal after edits; reset on reload; first Tab reaches skip link; successful mobile form; no JavaScript page errors. Desktop and mobile full-page screenshots were visually inspected. Mobile review found the select option text was clipped; shortened options to room names, leaving full rates in the room comparison, and reran the checks/screenshots. Breakfast wording was clarified to mean breakfast for two guests each day.

Tool limitations: shared Playwright MCP could not start because its profile was already in use. Sandbox browser launching had an invalid temporary path; local Chrome was successfully tested outside that sandbox. The sandbox-hosted HTTP preview was unreachable from that Chrome process, so file mode was used and verified instead. No live-server availability claim is made.

Not run: screen-reader session, full keyboard traversal, native mobile hardware/browser, Safari/Firefox, full WCAG audit, numerical color-contrast audit and real zoom. Native date format follows browser locale (the test environment showed mm/dd/yyyy); the checkout summary is Vietnamese. These do not establish real booking readiness. Before production, obtain actual location, images, rates, inclusions, access details and cancellation terms, then implement a real inquiry service and its failure/retry states.

## Skill evaluation observation

The discovery, visual-direction, implementation and verification references gave sufficient guidance to produce a distinct dependency-free implementation with explicit demo truth and real evidence. No domain-specific template or fixed font/color pair was imposed. The font-source/licensing advice is less directly applicable to system-font-only work; this prototype records the delivery choice instead. The two-composition suggestion was treated as conditional and not experimentally tested. No skill files were edited.

## Reviewer font correction — 2026-12-12
The independent initial output used Georgia with Times New Roman fallback. Central CDP inspection found the actual Vietnamese H1 mixed 24 Georgia glyphs with 5 Times New Roman glyphs. The earlier visual-only inspection did not detect the font-coverage problem; it must not be treated as proof of a single-family render. The original desktop view is preserved at `../../reports/2026-12-12/moc-an-desktop-before-font.png`.

Following reviewer instruction, display/headings and serif accents now use installed Times New Roman directly, preserving the quiet serif direction and existing sizes, palette, content, layout and interactions. CDP in Chrome 158.0.8127.90 reports Times New Roman for all 29 H1 glyphs. Final desktop and mobile screenshots were reviewed after the change. No downloaded font or font redistribution is involved. This is a reviewer correction, not the independent first output.

The shared runner `python evals/verify_projects.py --output evals/reports/2026-12-12` passed 136 outcome assertions across three projects at 320, 390, 768 and 1440px. This project's dates, validation, keyboard success, focus, reload, overflow and page errors were rechecked at all four widths. The runner defaults to a new timestamped evidence directory when `--output` is omitted; the dated report preserves this evaluation. Cross-platform font behavior remains unverified.
