# Framer and motion evidence

Use this reference when the source includes responsive variants, pinned scenes or animated media. Rebuild the observed behavior in the project's framework. Generated node names can aid inspection but should not dictate component structure.

Inspect visible variants at each breakpoint after hydration. Hidden desktop/mobile duplicates are not extra sections. Check revealed content individually; full-page captures can miss offscreen animations. Verify static versus variable font metadata before declaring weight ranges.

Identify the driver: time, scroll progress, entry into view, pointer or explicit action. Use real wheel/touch/keyboard input where supported; programmatic scrolling can bypass input handlers. For pinned scenes, measure activation, travel and release, including reverse direction. Determine whether a complex visual is media before recreating it procedurally.

Observe a complete animation cycle and dependencies such as SVG symbols or external styles. Check navigation away/back, controls during transitions, and cleanup of running loops. Record any renderer approximation. Validate initial, active and settled states alongside the reduced-motion and failure checks in the parent playbook.
