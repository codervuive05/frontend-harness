---
name: frontend-harness
description: >-
  Design, redesign, implement, repair, and verify frontend interfaces across web
  and native apps. Use for UI/UX briefs, project-specific fonts, color roles,
  layout, design systems, responsive and accessible UI, Figma or image-to-code,
  interface cloning, logos, image/video assets, charts, 2D, motion, shaders, 3D,
  or browser and native UI testing.
  Route each task to the smallest relevant set of playbooks and verify the real
  deliverable through the project's normal entry points.
metadata:
  version: "0.1.0"
---

# Frontend Harness

Use this skill and its relative Markdown references in any host that supports Agent Skills, or pass the entry point and relevant references together when working from attachments. Interpret intent, read project context, and select tools already available in the host. When the optional CLI is available, use it to inspect the project, suggest references, and record evidence. Otherwise, apply the routing table and write evidence using the project's conventions. In an attachment-only session, work from the supplied inputs and state which execution or live checks still require a repository or runtime.

## Understand the request

1. Read applicable project instructions. Inspect the normal entry point and nearby callers, existing UI, relevant product or design documents, tokens, assets, and affected states. Treat observed UI and confirmed decisions as evidence. Confirm whether fixtures represent production data before using them to judge visual density or flow.
2. Identify the action (plan, design, redesign, build, clone, generate assets, repair, audit, or test), the surface (marketing, app, native mobile, data UI, or immersive), the required output (brief, mockup, editable Figma, code, media, or test evidence), and any explicitly requested capabilities. One app may contain multiple surfaces. Preserve the user's requested boundary between design, implementation, and verification. In faithful cloning, fonts/colors/layout describe the source to preserve; select a new direction only when adaptation is requested.
3. If the CLI is available, use `frontend-harness --project <root> route "<request>"` as a suggestion. Correct a wrong route using context and explicit filters or the table below. A small request can go directly to one playbook. For mixed work, share one brief and one set of acceptance criteria across the necessary modules. If a missing choice would materially change the result, ask only for that choice.

## Select playbooks

| Work | Read |
| --- | --- |
| Interpret a brief, plan a flow, or choose a surface strategy | [Product discovery](references/product-discovery.md) |
| Choose fonts, assign and distribute color, plan composition, or establish a design system | [Visual direction](references/visual-direction.md) |
| Redesign an existing UI or repair a defect | [Redesign and repair](references/redesign-and-repair.md) |
| Implement a frontend, responsive layout, or component | [Frontend implementation](references/frontend-implementation.md) |
| Design or implement native mobile UI | [Native UI](references/native-ui.md) |
| Work with Figma, mockups, images, or asset handoff | [Design assets](references/design-assets.md) |
| Reproduce a website, screenshot or recorded UI with matching behavior | [Interface cloning](references/interface-cloning.md) |
| Generate or edit website imagery | [Image generation](references/image-generation.md) |
| Generate, render or integrate a website video | [Video assets](references/video-assets.md) |
| Create or adapt logos, brand marks, favicons, icons and social previews | [Brand assets](references/brand-assets.md) |
| Build or check 2D graphics, diagrams, and charts | [Graphics and charts](references/graphics-and-charts.md) |
| Design interaction motion, scrolling effects, and transitions | [Motion](references/motion.md) |
| Build or review 3D scenes, shaders, or web asset pipelines | [Web 3D](references/web-3d.md) |
| Review UI, exercise real inputs, or report accessibility and regression checks | [Verification](references/verification.md) |

## Carry out the selected work

- For mixed requests, distinguish existing facts from the changes requested. Keep each requested step through delivery, such as creating a clip, integrating it, and testing playback. Carry explicit boundaries into implementation and verification, including no-code requests and existing flows to preserve.
- Keep the brief, product truth, existing functionality, and confirmed design decisions authoritative. Reuse compatible stack, tokens, components, assets, and established project documents. Make an intentional replacement direction when the request calls for redesign.
- Derive typography, color distribution, density, layout, and motion from content, audience, brand and user goals. A domain, template, style suggestion, or font library entry supplies options. Verify decisions against actual content and user actions.
- When reference examples do not fit, create a contextual direction and follow [the library growth workflow](references/library-growth.md). Reuse the configured shared library across projects and save sanitized new candidates or verified directions after the relevant checks.
- Read each selected reference and applicable project instructions. Loading tools or specialist guidance requires an actual need and availability in the session. A static preview, fixture, mockup, or successful build supplies only the evidence it can show.
- Follow internal links only for their stated condition. Read a shared contract once; do not recursively load the entire reference graph. Keep one brief, asset inventory and evidence record for the task instead of creating one per playbook.
- Exercise the requested deliverable through the normal entry point. Inspect the result if rendering is available; log the actual commands, observed interactions, blocked checks, and artifacts. Capture shared rules in the project's existing design document if this task establishes or changes durable decisions.
- For a web UI change, start the app and open its real route in a browser before delivery. Exercise the affected flows on desktop and a narrow viewport, fix problems, and rerun the browser checks. For native UI, use the relevant device or simulator.
- Before an authorized Git commit or push, run the project's lint, build, and test commands against the changes to be shipped. Fix failures and rerun the affected checks. Report checks that are unavailable or blocked and keep evidence tied to the revision tested.
