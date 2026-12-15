# Motion pattern index — retrieve by purpose

Read only when pattern selection matters. First establish behavior and necessity in `motion-reasoning.md`; `motion-engineering.md` owns implementation checks. These IDs identify reusable behavioral patterns, not compulsory animations. State communication is required even with no motion.

| Need | Read |
| --- | --- |
| Action, status, feedback, loading, microinteraction | `motion-patterns-feedback.md` |
| Component, navigation or state continuity | `motion-patterns-transitions.md` |
| Scroll, sticky narrative, gesture, direct manipulation | `motion-patterns-scroll-gesture.md` |
| Approved expressive signature or illustration | `motion-patterns-expressive.md` |

Retrieve relevant family/entry; no eager full catalog. Favor the smallest adequate mechanism. State/purpose, geometry, user control, accessibility, and performance filter candidates before stylistic taste. Compare no-motion/instant alternative. The Motion Designer is the selector, not the Cinematic Director or Layout Architect. Effects may combine when they express one event, not compete for property ownership.

## Pattern names
**Feedback** (`motion-patterns-feedback.md`): MI-01 Press acknowledgment, MI-02 Hover affordance, MI-03 Focus transition, MI-04 Toggle state, MI-05 Selection marker, MI-06 Copy confirmation, MI-07 Inline validation, MI-08 Pending action, MI-09 Determinate progress, MI-10 Indeterminate progress, MI-11 Skeleton placeholder, MI-12 Success state, MI-13 Error recovery, MI-14 Undo affordance, MI-15 Optimistic reconciliation, MI-16 Count/state change, MI-17 Busy-to-ready, MI-18 Reveal validation summary

**Transitions** (`motion-patterns-transitions.md`): MT-01 Disclosure expand/collapse, MT-02 Accordion group, MT-03 Tab indicator / panel change, MT-04 Popover emergence, MT-05 Modal enter/exit, MT-06 Drawer / sheet, MT-07 Toast appearance, MT-08 List insertion/removal, MT-09 Filter result swap, MT-10 Sort/reorder continuity, MT-11 Shared-element transition, MT-12 Route crossfade, MT-13 Hierarchy push/pop, MT-14 Layout morph / FLIP, MT-15 Staggered group entrance, MT-16 Inline preview swap

**Scroll-Gesture** (`motion-patterns-scroll-gesture.md`): MS-01 Once-only viewport reveal, MS-02 Scroll-linked progress, MS-03 Sticky context, MS-04 Discrete chapter switch, MS-05 Scrubbed sequence, MS-06 Scroll-linked mask, MS-07 Depth parallax, MS-08 Horizontal narrative, MS-09 Scroll snap gallery, MS-10 Section focus succession, MS-11 Drag reorder, MS-12 Swipe dismissal, MS-13 Pan/zoom workspace, MS-14 Scrubbable comparison, MS-15 Gesture snap-back, MS-16 Scroll restoration transition

**Expressive** (`motion-patterns-expressive.md`): ME-01 Masked type reveal, ME-02 Kinetic typography, ME-03 Image wipe / reveal, ME-04 Shape morph, ME-05 SVG path drawing, ME-06 Layered depth transition, ME-07 Object rotation / orbit, ME-08 Cursor-responsive motif, ME-09 Ambient loop, ME-10 Signature page arrival, ME-11 Animated illustration, ME-12 Particle / procedural texture
