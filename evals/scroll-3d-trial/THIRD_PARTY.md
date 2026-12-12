# Reference and asset provenance

- Reference experience: [3D Shoe Explorer by Bramus](https://scroll-driven-animations.style/demos/3d-shoe-explorer/css/), captured 2026-12-12. The website identifies its HTML/CSS/JS as [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). This trial reimplements the page and scroll controller from observed structure and measurements; it does not import the site's application JS or the floating `@bramus/sda-utilities@1` helper.
- Rendering library: [model-viewer](https://github.com/google/model-viewer), version **3.1.1**, matching the observed source. Its local fetched distribution retains its header notices; library license [Apache 2.0](https://github.com/google/model-viewer/blob/master/LICENSE). Reusing a renderer library is distinct from copying the website application.
- Fonts: **Exo 2**, loaded weights 900 upright / 100 italic as in the source. Google Fonts source and [OFL license](https://github.com/google/fonts/blob/main/ofl/exo2/OFL.txt). Fonts are retained locally for reproducible rendering, not bundled in Frontend Harness.

| Model | Creator in source credits | Source license |
| --- | --- | --- |
| Nike Air Max 90 | StudioAira! | CC BY-NC 4.0 |
| All-Stars Chuck Taylor | yanix | CC BY 4.0 |
| Sneakers Adidas Yellow & Black | mr.pinoux | CC BY 4.0 |
| DC shoe 250k f &8k tx | Meerschaum Digital | CC BY 4.0 |

The exact source URLs, byte sizes and SHA-256 hashes are in the local `evidence/source/capture.json`. The source's per-card attribution links are retained in the local page; their presence is not independent verification of every original upload. All four model files, the renderer and fonts are Git-ignored in `site/assets/`, remain on the user's computer and are excluded from skill/CLI distributions. This is a non-commercial local evaluation. Do not promote these models into the learned design catalog or treat them as assets for an unrelated commercial project.
