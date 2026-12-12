# Reconstruct an interface from evidence

Use for reproducing a website, screenshot, design frame or recorded interaction. Establish which pages, states and widths belong to the request and whether the goal is faithful reproduction or adaptation to the user's brand. Preserve the requested fidelity; do not silently turn cloning into a redesign. Existing project instructions and implementation stack still apply.

## Inspect before implementing

Map each requested source URL to a local route and owned files before editing. Preserve authored pages; resolve destination collisions without overwriting unrelated work. Treat query/hash differences as states where appropriate. Keep combined origins in separate route and style scopes. Verify literal URL segments through the target framework's routing rules. Internal links should use included local destinations; disclose links still leaving the clone.

For a live URL, use [Clone inspection](clone-inspection.md) to gather rendered layout, content, assets and state evidence. Treat DOM, computed styles and available licensed source as stronger evidence than guesses from appearance. Verify any technical explanation from a secondhand analysis before choosing its implementation.

For screenshots, record the original dimensions and what is visible; mark unobserved states and responsive behavior as inferred. A recording can reveal timing and transitions but cannot prove the hidden implementation. Identify whether an apparent UI panel is a real component, raster image, video or canvas before reproducing it. Do not invent a WebGL technique from its visual effect alone.

Keep a short page/section map and asset inventory in the project's existing documentation. Distinguish supplied, reusable, externally referenced, newly generated and missing assets. Use available project/source assets under applicable permissions. Do not bulk copy session data, credentials, tracking code or unrelated backend requests. If a reference cannot be inspected, record the gap and proceed only on the evidence supplied.

For Framer sites or scroll-driven scenes, also read [Clone motion inspection](clone-motion-inspection.md). Preserve observed motion rather than selecting a new effect by taste.

Treat routing as two passes. The request gives an initial playbook set; inspecting the source may reveal capabilities the user did not name. Confirm whether depth comes from CSS transforms, prerecorded media or a real mesh/shader renderer. Add [Motion](motion.md) and/or [Web 3D](web-3d.md) only when that evidence warrants them; update the CLI route with explicit capabilities when available. A URL's filename is not proof of a renderer. Record discovered capabilities and exclusions with the route so the implementation follows the observed source.

## Build and compare

Apply [Frontend implementation](frontend-implementation.md) for component, state and accessibility contracts. Extract source tokens and build a representative section before expanding; fidelity work does not require choosing a new palette or font catalog entry. Reuse authorized original imagery; record unavailable assets as approximations. Read [Image generation](image-generation.md) only for requested replacement/new imagery, and [Video assets](video-assets.md) when media integration needs it.

Compare reference and implementation at the same viewport, content, theme, scroll position and interaction state. Stabilize fonts and assets before a screenshot comparison. Review geometry, text wrapping, crop/focal point, color and interaction separately; a pixel-diff number alone cannot explain a mismatch. Fix large structural deviations before small shadows or decoration. Exercise keyboard and mobile paths after visual corrections.

Apply [Verification](verification.md) for shared browser checks and evidence status, and [Motion](motion.md) when effects are present. Report observed matches, approximations and untested states with paired evidence. Do not claim pixel-perfect fidelity without a defined tolerance, matching capture conditions and actual comparison. Source defects remain findings: distinguish intentional fidelity from agreed UX corrections. A disabled or inert source control does not justify inventing a working backend.

## Brand adaptation and reusable learning

Before delivery, run the project's production checks and revisit existing routes affected by shared styles. Include run instructions, route mapping, paired captures, actual check results and unresolved differences. A passing build alone does not establish fidelity.

When the user requests their own brand, replace identity, content and media coherently while keeping the chosen structural lessons. Read [Brand assets](brand-assets.md) for logo variants and [Visual direction](visual-direction.md) for tokens. Store only generalized original rules in the shared library; reference-site logos, source files and proprietary media do not become reusable learned assets merely because they were visible in a browser.
