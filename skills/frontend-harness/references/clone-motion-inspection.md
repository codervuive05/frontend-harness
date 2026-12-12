# Framer and motion evidence

Use this reference when the source includes responsive variants, pinned scenes or animated media. Rebuild the observed behavior in the project's framework. Generated node names can aid inspection but should not dictate component structure.

Inspect visible variants at each breakpoint after hydration. Hidden desktop/mobile duplicates are not extra sections. Check revealed content individually; full-page captures can miss offscreen animations. Verify static versus variable font metadata before declaring weight ranges.

Identify the driver: time, scroll progress, entry into view, pointer or explicit action. Use real wheel/touch/keyboard input where supported; programmatic scrolling can bypass input handlers. For pinned scenes, measure activation, travel and release, including reverse direction. Determine whether a complex visual is media before recreating it procedurally.

Identify the actual scroll container, axis, client size, scroll extent and snap points. A nested horizontal scroller can animate while `window.scrollY` remains zero. Compare forward and reverse motion at equal container progress; recalculate after resize. Keep deterministic fractional probes separate from real wheel/touch/keyboard checks and disclose any temporary snap override. For scroll-linked 3D, compare model orientation and visible rendering together: changing a property without a rendered frame is insufficient.

Observe a complete animation cycle and dependencies such as SVG symbols or external styles. Record source duration, easing, input driver and any renderer approximation; then use [Motion](motion.md) for interruption, lifecycle, reduced-motion and failure checks. Compare source/local samples at equivalent progress, not merely after both have settled. Report functional fidelity separately from intentional accessibility changes.
