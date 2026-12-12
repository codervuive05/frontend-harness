# Logo and brand assets for the web

Treat identity as part of the product's visual system. Read the brief and existing brand files first. Separate extending an established identity, producing a new logo, and preparing website variants. Preserve the approved mark when the request is limited to layout, export or theme support.

Read [Visual direction](visual-direction.md) when choosing new typography, palette or distribution so the identity and interface share a reasoned design system.

## Choose a coherent mark

For a new identity, derive a symbol or wordmark from the brand name, audience, product action and tone. Compare meaningfully different ideas when the direction is open; explain the differences in recognition, legibility and applicability. A small project may only need a wordmark and favicon. Do not force every brand into a mascot, luxury crest, dark-tech board or a fixed grid of mockups.

Use native vector editing or code for geometric marks, existing SVGs and coherent icon families. Image generation can explore illustrative or raster concepts; follow [Image generation](image-generation.md) for those outputs. An AI-generated logo board is a concept presentation, not an editable production logo. Do not label a PNG embedded inside SVG as a vector master. Do not imply trademark clearance or uniqueness merely from an original-looking result.

## Prepare the requested variants

| Asset | Decisions and checks |
| --- | --- |
| Wordmark/combined logo | Exact spelling, Vietnamese diacritics, spacing, baseline, symbol-to-name proportion and font licensing |
| Symbol/icon | Recognizable silhouette at actual small sizes, consistent stroke/weight, optical balance |
| Light/dark/monochrome | Intentional foreground variants and sufficient contrast on real surfaces, without automatic color inversion that changes the mark |
| Favicon/app icon | Readability at 16/32px and larger target sizes; appropriate padding and crop for the platform |
| Social/share image | Brand recognition, real title, safe margins and actual preview crop; requested platform metadata |
| Logo motion | Stable final mark, deliberate reveal, readable hold and static/reduced-motion alternative |

Inspect exports on light, dark and image/video backgrounds used by the site. Test header, footer, favicon and mobile placements; tiny internal gaps and fine strokes often disappear. Check transparent edges and the absence of a baked-in checkerboard. Keep masters and delivery formats distinct. Follow the site's actual icon/manifest requirements instead of exporting every platform size without a use.

## Handoff and consistency

Provide the requested editable master (such as real SVG paths/text with an explicit font dependency), delivery variants, minimum-use guidance, clear space and color roles. An uneditable raster concept remains labeled as such. Do not distribute font binaries just because a wordmark uses the family. Match the website's imagery, UI icon style and video end frame to the accepted identity without repeating the logo as decoration everywhere.

Record variant names, source, output paths and checked placements using the [asset record](../data/web-asset-record.example.json). Learn reusable identity/placement principles through [Library growth](library-growth.md); keep client marks and private brand assets in their project. The shared library is not permission to reuse another client's logo.
