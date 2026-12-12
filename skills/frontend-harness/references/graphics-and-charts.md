# 2D graphics, diagrams and charts

Identify whether the deliverable is a static illustration, SVG icon or diagram, interactive canvas, sprite, or data visualization. Use existing rendering conventions. Choose SVG when vector scaling and accessible structure help, canvas when the interaction or rendering workload needs it, and raster formats for appropriate source art. Inspect output at the target scale and verify asset rights.

For charts, start from the decision to support. Check data shape, units, time zones or definitions when relevant, and how missing values should appear. Match encodings to the question: comparison, distribution, trend, composition or relationship. Verify domain, axis labels and tick rendering with realistic data, outliers, narrow viewports and short series. Distinguish zero from missing. Provide access to important data through text or a table when needed and use marks or labels alongside color.

For visual graphics, confirm strokes and text stay readable at intended dimensions. Preserve diagram relationships and labels. A sprite pipeline should define grid or atlas layout, frame registration, scaling, runtime paths and animation frame timing; test in the target scene. For interactive canvas graphics, check input, resize, focus and a usable accessible representation when the graphic carries information or actions.
