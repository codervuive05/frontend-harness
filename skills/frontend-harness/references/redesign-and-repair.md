# Redesign and repair

Start with the actual affected screen and record the current behavior. Identify whether the requested change is a defect fix, visual refinement, or replacement of the visual direction. Trace the normal entry point, owning components and styles, interaction state and relevant breakpoints. Observe failures with representative text and data.

- For a defect, reproduce the symptom if practical, isolate the cause, make the smallest effective change, and repeat the specific interaction and nearby behavior. Check responsive sizing, system text, focus and relevant empty/error states that share the component.
- For refinement, name the usability or communication issue. Use the current components, tokens, tone and layout patterns when they support the request. Compare the affected screen before and after under the same conditions.
- For redesign, identify content, user actions, existing product contracts, and any brand constraints. Read [visual direction](visual-direction.md), define the proposed direction and migrate a vertical slice so style and behavior can be tested together. Use one consistent system for the requested surfaces.

Use visual comparisons as evidence of what is visible. Exercise behavior separately. Preserve product facts, user-provided content, functional semantics, form data and navigation unless the user requested a change. Report any scope that could not be reproduced or rendered.
