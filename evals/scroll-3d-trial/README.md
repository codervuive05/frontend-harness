# Scroll-driven 3D clone trial

Reference: [3D Shoe Explorer](https://scroll-driven-animations.style/demos/3d-shoe-explorer/css/) by Bramus. Local preview: [http://127.0.0.1:8767/](http://127.0.0.1:8767/).

This is a real standalone demo website with four GLB meshes rendered by model-viewer/WebGL. A nested horizontal scroller drives rotation, heading clipping and credit fading. It is not a CSS-only fake 3D card or a prerecorded shoe video. The test website is a reference artifact, not a replacement for the previously selected skill sources.


## Reproduce

Requires existing Python Playwright, Pillow and Chrome. From the repository root:

```powershell
python -B evals/scroll-3d-trial/inspect_source.py
python -B evals/scroll-3d-trial/build.py
python -B -m http.server 8767 --bind 127.0.0.1 --directory evals/scroll-3d-trial/site
```

In another terminal:

```powershell
python -B evals/scroll-3d-trial/recheck_framing.py
python -B evals/scroll-3d-trial/verify.py
python -B evals/scroll-3d-trial/profile_motion.py
```

`inspect_source.py` records real wheel navigation at 1440×900, 768×900 and 390×844 plus fractional probes with snap temporarily disabled. It saves the source measurements, model/font/renderer URLs, sizes and hashes. `build.py` generates the page from the observed asset/credit manifest; the page CSS and scroll controller are authored in this trial. All asset binaries remain local, Git-ignored and outside the skill distribution. See [THIRD_PARTY.md](THIRD_PARTY.md).

The main verification script measures geometry, progress-to-angle mapping and actual user inputs. It temporarily sets local model orientation to the captured source pose for a **separate asset/camera screenshot comparison**. That comparison is not proof of equal motion under input. Source and local movement are captured separately by `profile_motion.py`, which records both WebM videos and diagnostic rAF cadence. Headless rAF cadence is not a GPU frame-rate benchmark.

## Intentional UI/UX corrections

- Read scroll geometry on a scheduled frame, avoiding the observed source helper's one-event delay.
- Establish the unrotated model's auto-framing before applying scroll rotation.
- Add keyboard/gallery buttons, boundaries, a dialog with focus return and a manual reduced-motion toggle.
- Keep a useful static pose and readable credits under reduced motion. Prevent keyboard focus from entering visually hidden credit links during normal motion.
- Preserve names, credits and navigation if WebGL, a model file or the renderer module fails.

These are disclosed deviations from the source demo. The page is a functional reconstruction with UX corrections, not an assertion that every source defect was reproduced.

Local artifacts: `evidence/source/`, `evidence/local/`, `evidence/profile/`, `evidence/routing.json`. Scripts/report summaries are tracked; screenshots, videos and fetched models are retained locally and ignored by Git. Re-running a script refreshes its named artifact files, so use a separate trial copy if preserving a distinct future run. See [REPORT.md](REPORT.md) for outcomes and unresolved differences.

The follow-up writes to `evidence/framing-retest/`, `evidence/local-retest/` and `evidence/profile-retest/`. It retains the original 768 px screenshot and compares the Adidas camera and rendered scene with two independent source reloads. The late-load probe holds the Adidas request until the loading state is visible. The browser suite also exercises real WebGL context loss after rendering.
