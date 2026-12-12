# 3D, shaders and web assets

Determine whether the task is an asset, a scene, a shader/effect, or an integrated UI. Use the project's existing renderer and asset pipeline when suitable. Define the target devices, interaction, visual evidence, accessibility path, and performance envelope before investing in detail.

- For assets, check source and usage rights, scale, axes, origin, materials, texture resolution, geometry budget, animations and intended export. Inspect the exported GLB/glTF or chosen format in the actual renderer. Review materials and textures under target lighting; distinguish an accepted reference from a still-to-be-built asset.
- For scenes, establish camera framing, lights, controls and boundaries. Integrate loading, sizing, navigation and input with the surrounding UI. Ensure it works with scrolling and touch when targeted. Provide a suitable poster or usable fallback when the renderer is unavailable, slow or motion is reduced.
- For shaders, isolate the desired effect, test inputs and resizing, check color/alpha/compositing, and evaluate runtime under representative conditions. Avoid continuous heavy rendering when a static result or idle scene is sufficient.

Inspect first render, loading and failure states, interaction, resizing, cleanup and fallback. Check budget-sensitive assets and frames with available tooling. Record what was observed on desktop and mobile instead of assuming matching behavior.

## Integration checks

Keep primary navigation and calls to action in accessible DOM controls. Give the scene a defined container and update its size/camera together. Test pointer gestures alongside page scrolling. Stop or reduce rendering when the scene is not visible if the experience permits it, and release listeners, textures and renderer resources on unmount according to the stack's ownership rules.

Treat device pixel ratio, asset size, texture memory and draw work as measurable constraints. Begin with representative assets and lighting before increasing fidelity. When a shader fails, inspect compile diagnostics, supported features and texture inputs before changing the art direction. Exercise denied or unavailable graphics support and asset-load failure; the fallback must still explain the experience and preserve its essential action. Do not report a frame-rate budget as met without measured frames in a named environment.

For scroll-linked models, derive orientation from the observed container progress instead of elapsed time. Test both directions, snap settling, resized geometry and input at the first/last item. When motion is reduced, retain a useful static view and readable content. Verify a renderer/module-load failure as well as a missing model: a failed dependency can prevent component-level error handlers from running. Keep model credits and reuse conditions with the assets; a public demo does not make its models part of a freely reusable skill catalog.

Record camera orbit/target, field of view, pose and when auto-framing occurs. Applying rotation before a model's initial fit can change its camera target and apparent scale. Separate framing/asset comparison at a matched pose from motion comparison under real input; neither proves the other. If source dependency drift or loading order changes the reference, retain that evidence and identify intentional corrections instead of silently changing the baseline.
