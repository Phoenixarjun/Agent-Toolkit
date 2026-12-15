# Presentation and Editorial Layout Patterns

Load for weighted storytelling, media-led communication or expressive composition. These patterns work at region/page scale; none imply a mandatory marketing section. Combine with primitives and adapt to actual evidence and semantic priority. Patterns may be static or interactive; motion is a separate decision.

| ID / pattern | Best fit / geometry | Avoid when / simpler alternative | Responsive / motion boundary |
| --- | --- | --- | --- |
| S01 Editorial Split | A lead statement/explanation plus one meaningful visual, two unequal or equal regions | No visual evidence or competing subjects; use R01/P01 | Stack in semantic priority; visual must not obscure text; optional independent reveal |
| S02 Weighted/Bento Grid | Related heterogeneous modules benefit from simultaneous visibility and unequal emphasis; deliberate spans | Fillers, nested tiles, continuous reading or precise comparison; use R07/P07/S03 | Reflow by semantic priority and content minima; no filler cells; don't animate grid order unpredictably |
| S03 Asymmetric Editorial | Heterogeneous evidence with an editorial lead, aligned but unequal fields | Equal comparison or frequent repeat tasks; use O05 or R07 | Preserve anchors/DOM sequence; simplify offsets and overlaps at narrow width |
| S04 Full-Bleed Media | Authentic imagery or atmosphere provides significant meaning/brand expression | Media is decorative and delays action or requires unreadable overlay | Reserve size, contain important details, use separate text where needed; static image fallback |
| S05 Feature Alternation | Repeated paired explanations with distinct visuals and sequential reading | Many repetitions, scanning needs or zigzag harms focus; use S08/R03 | Same meaningful reading order on all widths; don't rely on alternating CSS order |
| S06 Masonry Gallery | Variable-aspect visual collection where exact comparison is not essential | Ordered list, keyboard navigation ambiguity, equal-attribute comparison | Use logical source order, responsive column count; avoid geometry that changes focus sequence |
| S07 Featured + Archive | A few high-signal items plus a browsable collection | All items are equally important or chronological ordering required | Lead/secondary distinction survives mobile; archive remains discoverable |
| S08 Evidence Panel | One factual claim paired with a real screenshot, chart, demonstration or supporting record | No evidence available; don't invent panels or statistics | Put source/qualification near claim; proof remains accessible without motion |
| S09 Expandable Index | Heterogeneous entities need scanning and optional details | Simultaneous comparison or essential facts hidden in collapsed content; use R07/R03 | Real disclosure control, summaries and direct access; expansion reflows naturally |
| S10 Sticky Narrative | Related evidence changes with a sequence and users benefit from persistent context | Simple reading, low attention budget, short viewports, scroll trapping | Define sticky bounds, clear non-sticky mobile/static alternative; motion owner handles state, not layout |
| S11 Stacked Sequence | Sequential panels/items communicate progression, focus or layered depth | Conceals independent options, requires scroll spectacle, or duplicates information | Natural flow on small/short screens; keep every essential item reachable and readable |
| S12 Typographic Statement | A short high-value message deserves isolation, no proof visual needed | Vague copy, huge type masking weak message or lengthy text | Natural wrapping, size constrained by measure; maintain legibility without forced line breaks |
| S13 Comparative Story | Contrasting approaches/outcomes clarified by narrative plus aligned evidence | Many structured attributes or precise numerical comparison; use R07 | Preserve comparison labels and scope; stack only if relationship remains clear |
| S14 Chaptered Scene | Bounded experiential narrative with meaningful scene progression | Important task depends on animation/3D, performance risk, no real story | Each scene has semantic content and exit; static/mobile fallback; director/motion/3D roles conditional |

## Compose across regions

Choose changes in visual density and composition according to the next question or task. A page may use one focal media-led region followed by quieter reading, structured proof and an ordinary action area; this is one possible rhythm, not an invariant. Ensure sections share meaningful anchors, gutters, typography and component language. Preserve identity when refining. If motion is requested, send spatial relationships, transition boundaries, content that cannot be obscured and static fallbacks to the coordinator; do not specify timelines in this layout file.
