# Frontend implementation

Use the project's framework, styling conventions and UI entry points. Read the target component and its normal callers. Locate tokens, reusable components, data adapters and test conventions. For a new area, build the smallest integrated slice that demonstrates real content layout and the primary flow.

- Put semantic structure and reading order first. Align visual order and keyboard order. Prefer native semantics and the established accessible component library for interactive primitives.
- Map established tokens into styling, and reuse project icons, assets, content patterns and states. Design around realistic text and data rather than editing the data to suit the composition.
- Build responsive behavior around targets supported by the project. Let content drive layout changes, wrapping and overflow. Check controls, images, overlays, nested scrolling, zoom and available input modes.
- Implement affected initial, loading, empty, success, error and retry states when they exist in the flow. Preserve form state, cleanup, focus and behavior users already depend on. Tag demo data when it could be mistaken for live content.
- Use the smallest dependencies needed for the requested feature. Assess asset payloads, font loading, image sizing, layout shift and native browser behavior. Check changed functionality through the real entry point.
