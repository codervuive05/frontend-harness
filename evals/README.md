# Contextual design trials

For a real website reconstruction and motion comparison, see the [end-to-end clone trial](clone-trial/README.md): three Books to Scrape routes plus a Bootstrap accordion component, with routing corrections and actual browser evidence.

For nested scrolling and real WebGL meshes, see the [scroll-driven 3D trial](scroll-3d-trial/README.md): four shoe models, text/renderer discovery routing, forward/reverse wheel, touch emulation, reduced motion and blocked-renderer/model failure tests. Matched-pose rendering and actual input behavior are assessed separately.

The [exhibition media trial](media-trial/README.md) covers routing a combined design, media integration and QA brief, shipping Vietnamese typography, and exporting then testing image, logo and video in a browser. It also records which assistant hosts could be exercised.

The [community catalogue trial](projects/tu-sach/README.md) covers a Codex CLI redesign of an existing Vietnamese search flow, the library reuse round trip and the router defect found by the independent trial.

CI runs the project entry points with Chromium and WebKit. Chromium also tests the exhibition's keyboard playback and failed-media state with temporary synthetic assets. Generated art, fonts and video are optional inputs for the more extensive local media evaluation. WebKit engine evidence covers the named Playwright environment.

These prototypes evaluate the skill's observable output across different briefs. They are outside the installed skill. Serve the repository using `python -m http.server 8765 --bind 127.0.0.1` and open `/evals/projects/<name>/`. Data and submissions are demonstrations.

See the [2026-12-12 report](reports/2026-12-12/REPORT.md) for original outcomes, reviewer corrections, screenshots and verification limits. `python evals/verify_projects.py` runs assertions against actual file entry points with Python Playwright and installed Chrome; these are optional evaluation dependencies, not CLI runtime dependencies.

## Reproduction protocol

Give an independent agent the canonical SKILL.md, the brief below, an isolated output directory and permission to build a local prototype. Do not prescribe the expected fonts, palette or layout. Preserve its design rationale. Record the skill/source revision and any later reviewer fixes separately. Evaluate actual browser output at 320, 390, 768 and 1440 CSS pixels, including the primary flow, keyboard, invalid/empty states and font loading.

| Project | Brief and acceptance |
| --- | --- |
| moc-an | Vietnamese eco lodge; couples choosing a quiet two-night stay. Compare lodging and submit a date inquiry with validation and an honest local confirmation. No invented live availability or reviews. |
| kho-nhip | Vietnamese stock operations; locate reorder items, search/filter inventory, inspect details and recover from zero results. Realistic long names and aligned quantities. |
| cham-nho | Children's art classes; parents compare age suitability and weekend logistics, filter by age and register interest with validation and local confirmation. |

Review audience/task fit, typography, color roles, composition, responsive behavior and action completion separately. Use passed/failed/blocked/not-run for objective checks; give reasons for subjective judgments. Compare the three reading orders and density, not merely their palettes. Do not claim a preference study, cross-model superiority or production readiness from three prototypes. Keep browser observations and any screenshots with the dated report. A new version should rerun the same briefs and preserve before/after evidence when testing a claimed improvement.
