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

CLI reports include the Git commit and dirty state observed before checks start, or `unavailable` when Git metadata cannot be read. A dirty checkout is not identified by its commit alone: retain the relevant patch or source snapshot with local evidence. If a check changes source, rerun verification against the resulting state before handing it off. Source metadata does not attest to manually reported observations.


## Publish an evidence gallery

Pair each rendered case with its brief, viewport, observed outcome and verification report. Compare revisions of the same project under matched content and states. Label a partial view or a saved frame with its capture scope. Give drag interactions a keyboard-operable control.

Link the runnable demo separately from screenshots and historical measurements. Check that embedded assets and controls still work under the showcase's actual URL prefix. Provide a poster, screenshot or clear status when optional video or 3D assets are absent.

## Browser review and Git delivery

Start the application and open the changed route in a browser. Check the visual result and exercise the intended interaction with realistic inputs. Cover a representative narrow viewport as well as desktop for responsive work. Fix observed defects and rerun the affected actions after each correction. Save the browser, viewport, and observed result in the evidence record.

For an authorized commit or push, use the repository's configured lint, build, and test commands. Run them on the revision intended for delivery, resolve regressions, and rerun the affected checks. If a command is missing or the environment blocks it, record the specific gap. Keep browser and automated-check results distinct.
