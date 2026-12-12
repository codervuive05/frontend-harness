# Generate and edit website images

Start with the image's job in the page: communicate a product, establish atmosphere, explain a concept, show an editorial story, supply texture or support a social preview. Inspect existing assets and any user references. Decide whether the requested work is generation, an edit preserving the original, or deterministic vector/code work. For logos and icon families, also read [Brand assets](brand-assets.md).

## Specify the asset in its composition

Record subject, audience, visual direction, palette relationship, lighting/material, aspect ratio, intended display area, focal point, safe crop and whether transparency is needed. Leave room for adjacent or overlaid copy when appropriate. Use real HTML text for website headings, buttons and accessible content. Product details and factual claims must come from project evidence; an invented product rendering should be identified as a concept.

For edits, identify the source and the exact invariants: product silhouette, identity, logo spelling, layout, materials or viewpoint. State the intended change separately. For an asset family, share a concise visual specification and a small stable set of references; do not accumulate generated variants as new reference truth without checking drift. Generate only the assets/variants needed for the task, not a fixed number per page or section.

## Select an available execution path

Prefer the host's applicable image-generation/editing tool and follow its actual schema, input requirements and save behavior. Inspect local input images before editing when the tool requires it. If the user has selected a provider or existing project pipeline, use that authorized path and verify its current capabilities. Check credentials by availability, never print them. Do not invent model names, resolutions, API parameters or a provider integration that the repository does not implement.

If no usable generator is available, deliver the asset brief/prompt and mark generation blocked or pending. A prompt file is not a generated image. A tool failure does not authorize changing to an unrequested paid service or uploading private references elsewhere. Respect the task's existing authorization and provider limits; do not create a separate approval loop for an already authorized generation.

## Review and integrate

Inspect the actual output at its intended size and crop. Check unwanted text, artifacts, product accuracy, identity continuity, transparency edges and relevance. On the page, check contrast under overlaid text, focal point at narrow widths, intrinsic dimensions, loading and fallback. Save selected assets in the project's normal asset directory when the tool exposes a usable output; do not reference an ephemeral generation path as the final deployment asset.

Keep the editable/high-quality master where appropriate and deliver web variants using available project tooling. Declare dimensions, responsive sources and alt text according to the image's function; decorative imagery should not compete with meaningful content for assistive technology. Record provider/source, prompt or edit intent, selected version, output paths and review status in the [asset record](../data/web-asset-record.example.json). Use the record as a template, not as a claim that automatic media validation exists in the CLI.
