# Figma, imagery and asset handoff

Identify the requested artifact, visual references, editable source, target canvas or viewport, and rights to use supplied files. Prefer relevant usable assets already in the project. Select image generation, a Figma connector, or code implementation based on the requested output and tools available.

Read the focused playbook for [interface cloning](interface-cloning.md), [image generation/editing](image-generation.md), [video production/integration](video-assets.md), or [logos and brand assets](brand-assets.md) when that is the task. An asset brief, concept board, exported asset and integrated web result are different deliverables; report the one actually produced.

For a new mockup, establish a brief with purpose, real content, hierarchy, desired visual quality and required states. Create coherent references for the needed surfaces, and inspect legibility at intended size. Treat mockups as visual evidence. For an editable design, use tokens, component variants, layout rules and meaningful naming in the target design tool.

For design-to-code, inspect the actual frame and its layout constraints, token bindings, variants and export settings. Use [Interface cloning](interface-cloning.md) for evidence-to-code reconstruction and [Frontend implementation](frontend-implementation.md) for component/state contracts. A live website is not an editable Figma source.

## Shared asset handoff

For any production asset, record source/permission, intended placement, local output path, format, dimensions, variants, crop, fallback and review status. Keep masters distinct from delivery files. The [asset record](../data/web-asset-record.example.json) is an optional template, not an automated CLI validator. Save outputs in the project's normal pipeline instead of relying on temporary tool URLs. Define intrinsic layout size, appropriate responsive sources and accessible description; decorative media should not compete with content. Verify actual loading, clipping, legibility and relevance in the target composition using [Verification](verification.md).

## Resolve ambiguous handoff

When a screenshot is the only source, use the evidence limits in [Interface cloning](interface-cloning.md). Ask for editable source only when required for the deliverable or fidelity.

For generated imagery, use [Image generation](image-generation.md) for composition, invariants and output review. A decorative illustration cannot establish factual evidence of a real venue or product.

For editable handoff, include component names, variants, layout constraints, typography/color roles, export specifications and the states actually authored. Confirm editability in the destination tool when available. An image of a Figma-like canvas is not an editable Figma deliverable.
