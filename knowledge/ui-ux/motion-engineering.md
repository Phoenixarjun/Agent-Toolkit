# Motion engineering — implementation and verification

Load when material motion is implemented or audited. This reference gives decision constraints, not dependency installation permission. Check actual target browser/stack docs and versions when choosing APIs.

## Mechanism ladder
| Mechanism | Fit | Limits / check |
| --- | --- | --- |
| Native state, CSS selectors/transitions | Hover/focus, simple state feedback, short changes | Ensure state and semantic attributes update independently; touch/keyboard alternatives |
| CSS keyframes | Small declarative sequence; controlled decorative loop | Stop/pause controls where required; cleanup and reduced motion |
| Web Animations API / existing motion library | Dynamic, reversible/cancelable or shared transitions | Cancel stale animations; avoid competing property writers; test rapid reversals |
| CSS scroll/view timeline | Progress-based effect when supported | Feature detection and visible static baseline; do not assume all timeline features available |
| Intersection Observer or existing library | Once-triggered effect; visible threshold | Not equivalent to continuous progress; never gate essential content on observer/JS |
| GSAP or project-standard timeline | Coordinated multi-step, pin/scrub or gesture sequences with justified need | Feature/stack compatibility, resize/refresh/teardown, no unnecessary dependency |
| Video/SVG/DOM with scene states | Media-led narrative with bounded assets | Static fallback and user controls; captions/description as appropriate |
| WebGL/3D | Real depth/inspection or spatial experience with proven value | Use optional Web 3D skill only when justified and available; no unauthorized renderer dependency or fabricated scene |

## State and timing
- Source of truth remains actual application state; visual interpolation is derived. In-flight updates must be retargeted or canceled, not queued indefinitely. Use sequence IDs or cancellation for async callbacks; stale completion cannot overwrite newer intent. Don't wait for animation end to commit truth, dismiss, retry, focus or navigate when user expects immediate response. Keep exit nodes from receiving focus; mount/restore focus according to real interaction pattern. Test interruption at start, middle, end, repeated toggles and route unmount.
- Easing and duration describe perceived behavior; use shared roles rather than a unique curve per element. Spring parameters depend on library conventions; validate overshoot, settling and device behavior, don't copy arbitrary constants. Avoid misleading elastic effect on critical or destructive controls. No animation on disabled/unavailable action implying success.

## Scroll contracts
- Distinguish discrete triggers (`enter`, `exit`, selection) from normalized progress `p = clamp((scroll - start)/(end - start),0,1)` when end > start. Degenerate intervals use discrete/static fallback. Define stable section IDs and state anchors; evaluate `state = f(p)` for a scrubbed sequence instead of accumulating deltas/callback counts. Fast jump/reverse and restored navigation must converge to correct state. Time smoothing may lag; semantic state must not. Preserve native scrolling, anchors and history.
- Measure after fonts/media load and when relevant dimensions change; refresh/recalculate safely on viewport/orientation/content changes. Avoid forcing pin or horizontal scroll on mobile. Keep sticky bounds clear of focus and navigation. Revert styles, listeners, observers, timelines and timers on route/unmount or preference change. Avoid global kill operations that affect unrelated components.

## Accessibility and performance
- CSS `prefers-reduced-motion` and JS animation logic must agree. Default static content is available before JS, when unsupported, on asset failure and on reduced motion; replace spatial motion with instant/state/quiet alternative. Do not autoplay audio. Apply WCAG 2.2 2.2.2 pause/stop/hide requirements for applicable auto-moving/auto-updating content; avoid flashing hazards (2.3.1). Disabling nonessential interaction animation is an additional project default, aligned with 2.3.3 (AAA), not misrepresented as AA. Preserve status text, semantic roles, keyboard interaction, focus visibility/order and accessible alternatives to pointer/drag. Announce semantic updates rather than continuous frames.
- Prefer transform/opacity for discretionary movement when adequate; they may still incur paint/compositing costs. Profile real layout/paint, layer memory, script tasks and input delay rather than claiming hardware acceleration. Avoid blanket `will-change`, read/write layout thrash and per-frame unbounded DOM work; pause offscreen work. Limit media bytes, use responsive sizes, reserve space. Compare target device and baseline; define project-specific frame/time/byte targets, record instrumentation and sample conditions; no invented FPS or universal thresholds.

## Verification matrix
| Test | Required observation |
| --- | --- |
| Rest / pending / success / failure | Real state, truthful feedback, recovery |
| Rapid repeat / reverse / cancel | Latest intent wins; no stale focus/style/handlers |
| Keyboard / touch / pointer | Equivalent essential tasks and focus |
| Reduced motion / JS unavailable | Core message and action work; no hidden content |
| Deep link / back / resize / fast scroll | Correct scene state, geometry and normal scroll |
| Route/unmount/remount | No leaked listeners, overlays or loops |
| Actual device or documented emulation | Measured frame/layout/input/asset behavior; label gaps |

References: W3C WCAG 2.2 and APG, MDN prefers-reduced-motion/scroll-driven timelines/View Transition API, web.dev animation performance and GSAP ScrollTrigger docs; see SOURCES.md. These are checks, not conformance or performance certification.
