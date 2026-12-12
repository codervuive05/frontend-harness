# Reconstruct an interface from evidence

Use for reproducing a website, screenshot, design frame or recorded interaction. Establish which pages, states and widths belong to the request and whether the goal is faithful reproduction or adaptation to the user's brand. Preserve the requested fidelity; do not silently turn cloning into a redesign. Existing project instructions and implementation stack still apply.

## Inspect before implementing

Map each requested source URL to a local route and owned files before editing. Preserve authored pages; resolve destination collisions without overwriting unrelated work. Treat query/hash differences as states where appropriate. Keep combined origins in separate route and style scopes. Verify literal URL segments through the target framework's routing rules. Internal links should use included local destinations; disclose links still leaving the clone.

For a live URL, inspect the actual rendered page with available browser tools. Capture matching desktop/narrow views, full-page structure and important states. Record fonts actually rendered, weights, line heights, content widths, spacing, colors, borders, image crops, sticky behavior and breakpoints. Check menus, hover/focus, forms, overlays, scroll effects, loading and navigation through real inputs. Treat DOM, computed styles and available licensed source as stronger evidence than guesses from appearance.

For screenshots, record the original dimensions and what is visible; mark unobserved states and responsive behavior as inferred. A recording can reveal timing and transitions but cannot prove the hidden implementation. Identify whether an apparent UI panel is a real component, raster image, video or canvas before reproducing it. Do not invent a WebGL technique from its visual effect alone.

Keep a short page/section map and asset inventory in the project's existing documentation. Distinguish supplied, reusable, externally referenced, newly generated and missing assets. Use available project/source assets under applicable permissions. Do not bulk copy session data, credentials, tracking code or unrelated backend requests. If a reference cannot be inspected, record the gap and proceed only on the evidence supplied.

Read [Clone inspection](clone-inspection.md) when gathering assets and responsive evidence. For Framer sites or scroll-driven scenes, also read [Clone motion inspection](clone-motion-inspection.md).

## Build and compare

Extract shared tokens and build a representative section before expanding. Preserve real text, semantic controls and content order. Use the project's component conventions; reproduce behavior with normal application state rather than a flattened screenshot. Reuse authorized original imagery for fidelity; if an asset is unavailable, explicitly record the approximation. Read [Image generation](image-generation.md) only when replacement or new imagery is needed, and [Video assets](video-assets.md) for media elements.

Compare reference and implementation at the same viewport, content, theme, scroll position and interaction state. Stabilize fonts and assets before a screenshot comparison. Review geometry, text wrapping, crop/focal point, color and interaction separately; a pixel-diff number alone cannot explain a mismatch. Fix large structural deviations before small shadows or decoration. Exercise keyboard and mobile paths after visual corrections.

For effects, check initial, intermediate and end states, interruption, reduced motion and renderer failure. A screenshot cannot establish animation fidelity. Report observed matches, approximations and untested states with paired evidence. Do not claim pixel-perfect fidelity without a defined tolerance, matching capture conditions and actual comparison.

## Brand adaptation and reusable learning

Before delivery, run the project's production checks and revisit existing routes affected by shared styles. Include run instructions, route mapping, paired captures, actual check results and unresolved differences. A passing build alone does not establish fidelity.

When the user requests their own brand, replace identity, content and media coherently while keeping the chosen structural lessons. Read [Brand assets](brand-assets.md) for logo variants and [Visual direction](visual-direction.md) for tokens. Store only generalized original rules in the shared library; reference-site logos, source files and proprietary media do not become reusable learned assets merely because they were visible in a browser.
