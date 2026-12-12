# Grow the reusable design library

Apply this workflow when a project exposes a gap in the bundled examples or the configured shared library. The library supplies options; the current brief and existing brand remain authoritative. Read [Contextual design](contextual-design.md) before deriving a new direction.

## Discover the gap

Inspect relevant bundled entries and the shared library configured for this environment. Compare audience, screen job, language, content density, primary action and constraints. Explain the missing capability briefly. Do not force the nearest sector label onto an unsuitable project, and do not add a duplicate simply because a client has a different name.

Create an original direction that solves the current task. Record typography roles, font sources and language/fallback observations; six base palette roles; which areas carry background, secondary emphasis and accent; layout/reflow; and important states. Existing entries can be combined when compatible. The catalog need not contain every possible combination before implementation starts.

## Learn from the result

Implement and review the relevant screen before calling a direction verified. Observe font rendering, text contrast, narrow/wide layout and the primary flow. Preserve failed or blocked checks honestly. Generalize the useful rule from the project: replace client names, private figures, customer content, internal paths and proprietary assets with neutral descriptions. Do not export client source code or font binaries into the library.

Save a candidate if the idea is promising but checks are incomplete. Save a verified entry only when the required checks have passed with concrete notes. These notes are agent-reported evidence; CLI validation checks their structure and color calculations, not the truth of a visual judgment. Keep the project's actual evidence separately and describe the tested environment in reusable notes.

When a shared library path is configured and this workflow is authorized, perform the local learning step as part of finishing the project. Summarize the new entry and its status in the handoff. A later task reads the same library through the CLI or directly as JSON if the CLI is unavailable. Updating the local library does not itself publish anything to GitHub or update other computers. Remote sync uses the user's established Git/storage workflow and its authorization.

## Portable storage and conflicts

Use the optional CLI's `learn` command with a reusable JSON record and `--library <shared-directory>`, or the configured `FRONTEND_HARNESS_LIBRARY`. The `catalog` command reads the same location alongside the bundled examples. Keep the user library outside installed package files so reinstalling or changing hosts does not erase it. In a Markdown-only host, read the configured JSON entries and preserve the same schema/status rules; if no writable shared location is available, leave a candidate artifact in the project and report sync as pending.

Use [the bundled input example](../data/learn-candidate.example.json) as the schema, replacing its content and evidence with observations from the current task. Include exactly one direction per input and only the fonts it uses. Allowed surfaces are `marketing`, `product-ui`, `reading`, `data-ui`, `native-mobile`, and `immersive`. Palette roles are `canvas`, `surface`, `text`, `muted`, `action`, `action_text`; typography requires `heading` and `body`, with optional `data`. Use public HTTPS font source URLs, without credentials or query strings. A candidate still needs concrete evidence of its current status. A verified entry requires passing reported `visual`, `typography`, `responsive`, and `accessibility` checks; any additional recorded check must also pass. All five base text pairs must reach 4.5:1. State additional untested production conditions in the notes rather than generalizing a sample check to every device.

Entries have stable identifiers. Reimporting the same record is idempotent; conflicting content needs a new versioned identifier. Do not silently replace a previously learned rule. When a candidate becomes verified, import a new identifier with notes explaining what was tested and which candidate it supersedes. Keep candidates out of normal recommendations unless explicitly exploring them. A new rule is one option for its context, never a global preference.

Configure the library once in the host environment or pass its path explicitly. The skill runs this workflow during a task; it is not a background service that watches arbitrary projects. Do not assume another AI host shares the same environment variables or filesystem: report its configured path and verify one catalog read when setting it up.
