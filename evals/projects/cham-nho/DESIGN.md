# Chấm Nhỏ — reviewed prototype

## Scope and product truth
Vietnamese fictional children's art studio. Parents identify an age-appropriate weekend class and try a local interest form. All course, schedule and brand content is demonstration data. No prices, credentials, reviews, enrollment counts or availability claims. No backend, persistence, analytics or external requests. Open `index.html` directly; product runtime has no dependencies.

## Evaluation history: initial convergence, then reviewer correction
The independent first output used cream/green, Georgia headings and a split copy/art hero. Central review found it converged with Mộc An's retreat page despite a different audience and task. That is a failure of independent visual differentiation, not an independent success. The original screenshot is preserved at `../../reports/2026-12-12/cham-nho-desktop-before.png` (copied from the root workspace screenshot without deleting it).

A reviewer-directed correction changed only this project's CSS and this document. It must not be attributed to the original independent worker. HTML, course data and JavaScript interactions are unchanged. The original CSS remains followed by a clearly marked correction layer so the intervention is traceable.

## Current direction and distribution
Use a crisp, playful class-selection page. Light lavender `#f4f1ff` is the main canvas; white panels hold class facts and the form. Cobalt `#334bc4` marks actions and active age filters; berry `#a52e72` accents the invitation and drawing. Ink `#26224b`, muted `#625a79`, border `#d7d0ea`, error `#a32445`, focus `#af256b` have explicit semantic roles. Warm yellow, blue and pink remain in individual class artwork. The result is visibly different from Mộc An's olive/cream landscape retreat.

The large decorative split illustration is hidden through CSS. A compact centered introduction puts the age question, filters and actual class illustrations high on desktop. At 390px the copy aligns left, age controls wrap, and illustrated course cards stack. Class illustrations carry the playfulness while practical information stays in white panels. Rounded controls and heavier sans headings suit the energetic creative brief. No carousel or motion is needed.

Typography uses installed Segoe UI with Arial/sans-serif fallback for body and headings. Display 39–60px, bold; section heading 28–34px, bold; body 14–16px with generous line height. Font files are neither copied nor fetched. The first correction used Arial but CDP showed Arial Black plus Times New Roman for Vietnamese heading glyphs; that visible mixed-family result prompted a second correction to Segoe UI, already observed to cover the Vietnamese heading in the inventory prototype. System delivery remains platform-dependent. See the report JSON for actual rendered font evidence.

## Behavior preserved
Native links/buttons/selects retain keyboard semantics. The skip link goes to classes. Age filters announce result count. Choosing a class fills age/class and focuses parent name. Changing age clears an incompatible class and disables incompatible options. Submit validates name, email, age and class, focuses the first error and preserves input. Success explicitly says nothing was sent or reserved; edits dismiss success and reload clears data. Reduced motion disables smooth scrolling.

## Verification
Run `python evals/verify_projects.py` from the harness root with Python Playwright and installed Chrome. The script opens actual file entry points, uses real browser interactions, asserts each outcome, captures screenshots and writes `evals/reports/2026-12-12/verification.json`. Failed assertions produce a nonzero exit. No shared MCP browser is used.

Coverage for Chấm Nhỏ at 320, 390, 768 and 1440px: document overflow, skip-link focus, age filtering, class selection and focus, blank-name error, malformed-email error, incompatible-age reset, keyboard Enter success, explicit unsent confirmation, success focus, editing and reload reset, no page errors. Desktop and mobile screenshots were visually reviewed; final screenshot generation follows the typography correction. The shared runner also checks Mộc An validation/date calculation and Kho Nhịp search/empty/filter/modal Escape and focus restoration.

Not tested: actual parent usability research, screen readers, full tab-order audit, native mobile hardware, other browsers, complete contrast audit, real zoom or backend behaviors. This is a prototype evaluation, not evidence of real registration readiness.

Final run: 136 assertions passed across all three projects in Chrome 158.0.8127.90. CDP reports Segoe UI Black for all 23 measured H1 glyphs, with no Times New Roman fallback in that heading. Final desktop and mobile screenshots were visually reviewed. Run without `--output` for a new unique timestamped evidence directory; this evaluation explicitly used `--output evals/reports/2026-12-12`.
