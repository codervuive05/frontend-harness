# UI verification and handoff

Turn the request into observable criteria. Record project entry point, revision or source state, environment, viewport or device, data type, actions, expected result and observed outcome. Use the application's ordinary local route or supported environment. Keep test actions within the authorization of the task.

| Area | Evidence to collect |
| --- | --- |
| Visual | Before/after or approved reference, matching content, desktop and narrow widths when supported, representative themes and states |
| Behavior | Real clicks, forms, navigation, retry, keyboard or other relevant inputs, with verified responses and persistence where required |
| Accessibility | Relevant keyboard path, focus, semantics or labels, text/zoom, contrast, reduced motion, and manual review for criteria an automated scan cannot judge |
| Assets and charts | Loaded assets, legibility, correct mapping, behavior when loading or data is missing, and supported fallbacks |
| Motion and 3D | Trigger, interruption, input, loading, reduced motion or fallback, and representative performance observations |

Use available tools such as browser automation, manual inspection, platform simulators, component runners, screenshot comparisons and accessibility scans. Record each result's scope. Use plausible data with fixtures and describe their limits. Pin stable inputs when screenshot comparison matters. Recheck corrected defects and nearby behavior, including narrow screens when affected.

## Review the rendered design

Start from the rendered screen at matching content, states and sizes. Describe the apparent primary action and reading order based on the screen, then compare those observations with the brief. Check whether headings and data are distinguishable, accent placement matches action priority, and the layout gives enough room to real content. For a redesign, compare before and after under the same conditions and retain affordances that already worked.

Write each actionable finding with a location, reproduction state or viewport, user impact and the smallest useful correction. Give precedence to blocked workflows, inaccessible controls and misleading content. Distinguish those findings from improvements to visual polish. Capture a follow-up view and exercise the action after fixing an issue. When comparing two directions, record the actual tradeoff each introduces for this use case.

For contextual design trials, use an independently implemented brief where possible. Keep the original request, selected references, design decisions, output and reviewer changes. Compare typography, palette distribution, reading order, information density and primary flow separately. Record font loading and fallback as separate results. Automated overflow and contrast checks supplement visual inspection; they cannot establish aesthetic fit or user preference. Three successful samples do not validate every supported surface, host or model.

Use evidence terms consistently: **passed**, **failed**, **blocked**, **source-only**, and **not run**. A build or static scan only supports claims about the check actually run. Treat a manual observation provided to the CLI as reported evidence, and tie it to this task and source state. Leave gaps visible at handoff. When using `verify`, preview check commands before requesting trusted one-shot checks.
