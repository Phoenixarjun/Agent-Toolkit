# Layout Primitives and Responsive Engineering

Load for actual layout geometry or responsive decisions. The primitives below are independently written practical descriptions inspired by composable layout traditions (see package sources); they are not borrowed code or a requirement to use a CSS library.

## Core spatial method

Design from content relationship: proximity indicates grouping; alignment makes structure legible; different weights must communicate real differences; repetition supports learned tasks; negative space separates and focuses. Use existing spacing and grid tokens; avoid decorative borders where spacing alone expresses the relationship. Decide macro alignment and measure, then group spacing and component rhythm. Let content establish minimum size and meaningful break thresholds. Test actual content rather than fixed mockup heights. CSS Grid is useful for 2D alignment; Flexbox for one-dimensional flow; normal document flow for reading; container queries for reusable component behavior where supported. Prefer logical properties for writing-mode adaptability. Select appropriate browser/platform support and fallbacks.

| ID / Pattern | Use when / spatial mechanism | Avoid / failure | Responsive transformation / handoff |
| --- | --- | --- | --- |
| P01 Stack | Vertical reading or dependent items; natural flow and meaningful gaps | Equal gaps between unrelated and related items | Allow natural growth; keep reading order; no fixed-height text |
| P02 Cluster | Related labels, actions, metadata; flex wrapping along inline axis | Dozens of equal-salience pills or ambiguous controls | Wrap naturally; preserve target size and primary action; don't force one line |
| P03 Center | Reading or bounded content needs a comfortable measure | Centering all long text or hiding wider evidence | Max inline measure, fluid gutters; keep full-width controls if needed |
| P04 Box | A distinct surface or bounded semantic group needs padding/border | Nesting decorative containers; false grouping | Content-driven padding and height; remove visual container if unnecessary |
| P05 Sidebar | Main flow with context/navigation/support rail | Rail crowds primary task; sidebar needed but hidden | Reflow rail into explicit prior/adjacent region or accessible disclosure; keep essential context |
| P06 Switcher | Related columns should switch together at content threshold | Arbitrary desktop-only widths or uneven reading order | Switch to vertical flow when each column can't fit; preserve priority |
| P07 Auto-fit Grid | Homogeneous items with minimum usable width | Independent lengths causing accidental whitespace or unequal semantics | Auto-fit/minmax or explicit content break; avoid clipping and filler |
| P08 Cover | One meaningful focal region with optional top/bottom anchors | Fixed 100vh trapping content or oversized blank areas | Use min-height only where earned; allow growth, account for mobile chrome |
| P09 Frame | Media with defined aspect ratio or crop behavior | Crop evidence, text, diagrams or important details | Preserve focal region; use contain when crop loses evidence; reserve dimensions |
| P10 Reel | User benefits from a row of browsable media/options | Hide essential next steps behind sideways scroll | Clear overflow affordance, keyboard and touch, no global horizontal overflow; offer visible alternative |
| P11 Overlay | Temporary contextual layer or purposeful overlap | Obscured focus, essential text over arbitrary image | Ensure readability, focus and dismiss behavior; switch to inline when space constrained |
| P12 Split | Two related views/areas need simultaneous access | Force side-by-side where no comparison exists | Preserve simultaneous values with paired rows or necessary local scrolling. Use a separate detail view only when a user can finish without comparing both sides |
| P13 Intrinsic Form Group | Related inputs with labels/actions and feedback | Label separation, fragile equal-width controls | Group by task; allow wrap, error growth and local logical order |

## Responsive contract checklist

- Prioritize what is visible and operable at the narrowest meaningful size. Include representative mobile (e.g. 375–430), desktop (e.g. 1280–1440), and tablet/intermediate widths where layout changes. These are inspection samples, not fixed design breakpoints.
- WCAG 2.2 AA reflow: where applicable, content at 320 CSS px width must remain usable without requiring two-dimensional scrolling; essential two-dimensional regions such as data tables/maps may have local scrolling. Verify actual zoom/text-spacing behavior. Do not hide overflow to conceal defects.
- Preserve logical reading and focus sequence through CSS rearrangement. Consider long strings, localized content, RTL, CJK where relevant, form errors, missing media, large values, keyboard-only navigation and touch. Use the appropriate WCAG target-size criterion with its exceptions rather than universal arbitrary pixel bans.
- Specify how persistent/sticky elements behave in short heights, zoom and narrow view. Ensure important controls/focus are not obscured. Avoid scroll traps, hover-only access and accidental layout shifts. Reserve media dimensions if appropriate. Preserve essential content in reduced-motion/static state.
- Test real interactions, not just resting screenshots. Report source-only checks as such. A layout proposal is not a rendered pass.
