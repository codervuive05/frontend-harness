# Motion and interaction effects

Define what each movement explains: feedback, orientation, continuity, hierarchy, or part of the requested expression. Match amplitude, duration and timing to the surface and the user's task. The main task should stay predictable and respond during interruption or rapid repeated input.

Use existing animation utilities and state transitions when feasible. Choose simple CSS for simple effects and a runtime when sequencing, timeline control, gesture physics or authored assets justify it. Prefer compositor-friendly properties for frequent animations; profile representative hardware when scroll, blur, particles, layout or continuous rendering make performance material.

Check initial and end frames, interruption or reversal, navigation and cleanup, touch and keyboard input, resize, and reduced motion. Keep information and actions reachable when scroll animation, pinning or hover effects are absent. Test the resulting flow, including when assets are slow or skipped. Record the scene or action tested and any performance limits.

## Diagnose a reported defect

| Symptom | Inspect first | Correction to test |
| --- | --- | --- |
| Repeated clicks leave a panel between states | State ownership, pending callbacks and animation cancellation | Derive the final state from the latest intent; cancel stale work and retest rapid reversal |
| Motion stalls during filtering or navigation | Main-thread work and layout/paint in a performance trace | Reduce the measured expensive work; use CSS or WAAPI for suitable independent effects |
| Scrolling fights a dragged scene | Pointer capture and touch gesture ownership | Limit gesture capture to the intended control and preserve ordinary page scrolling |
| Hidden content still receives keyboard input | Focus order and transition completion | Move focus intentionally and remove hidden controls from interaction when appropriate |
| Reduced motion loses a reveal or confirmation | Whether content visibility depends on animation callbacks | Preserve the end state and feedback without displacement |

Declare transition properties explicitly. Use layer promotion only for an observed issue, and check its memory cost; it is not a general cure for slow code. A browser trace on one desktop is evidence for that environment, not proof of mobile frame rate. Keep duration and easing as task-specific decisions rather than copying one curve everywhere.
