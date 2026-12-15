# Typography craft — design a reading system

Use `typography-and-color.md` and `visual-system.md` for baseline roles and tokens. Load this only for material type decisions. Typography is a hierarchy, content-fit and identity problem before it is a font-selection problem.

## Method
- Inspect actual language/script, glyph coverage, numbers, content length, reading distance, display density, current fonts/license/loading and user settings. Decide roles (display, page/section title, body, control, metadata, code/data) before families. A familiar system font is appropriate for many interfaces. A display face can add subject-specific character; do not choose a trendy typeface merely to avoid defaults.
- Establish role relationships with weight, optical size, line-height, measure, tracking, case and contrast. Select a modest scale; modular ratios are exploratory aids not mandatory. Avoid all headings huge or all metadata tiny/faint. Use semantic heading levels independently of visual size. Body measure around 45–75 characters for long Latin-script prose is a starting heuristic, not a universal rule; adapt script, device and subject. Support 200% text enlargement and applicable text spacing/reflow. Never solve wrap by hiding essential words.
- Compare real strings: the longest heading, a paragraph, price/units, date, status, button label, mixed scripts, error, tabular values. Inspect wide and narrow wraps, glyph baselines, weight jumps, fallback metrics and line breaks; fluid size with bounded min/max if justified. Use `rem`/relative sizing, not fixed viewport-only font sizes. Coordinate geometry with Layout when a font changes height/width.
- Font pairing: choose complementary roles and compatible x-height/metrics rather than multiple personalities. One family may suffice. Select real available weights; use variable optical size when font supports it. Font subset/lazy strategy must preserve glyphs and licenses; do not block content while fonts load. Check fallback layout shift and performance. Language-appropriate shaping, direction, punctuation, vertical rhythm and line breaking need locale-specific tests, not Latin defaults.
- Perform optical refinements only at actual rendering: apparent alignment of letters/icons, hanging punctuation where appropriate, tracking/case and numeric alignment. Do not overwrite semantic focus order or hit targets for optical neatness. Preserve meaningful emphasis in reduced-motion and forced-colors modes.

## Type patterns
| ID | Pattern | Use and construction | Risk/check |
| --- | --- | --- | --- |
| TY-01 | Single-family hierarchy | One family with distinct role weights/scale; strong baseline for product UI | All same weight; test scan and fallback |
| TY-02 | Display + workhorse | Characterful display paired with readable body/control family | Too much display in dense controls |
| TY-03 | Editorial serif + sans | Long reading or narrative voice; roles not font novelty | Real glyphs/measure, avoid faux luxury |
| TY-04 | Grotesk editorial | Tight headline with open body and clear type rhythm | Crowded line-height and poor wrapping |
| TY-05 | Quiet technical | Monospace only for values/code; ordinary UI type for prose | Developer costume; actual alignment |
| TY-06 | Tabular numeric | Stable columns/metrics; align decimal/unit when relevant | False precision, variable-width numerals |
| TY-07 | Data-dense role scale | Compact labels with readable data and clear row rhythm | Tiny text and weak contrast |
| TY-08 | Statement typography | One expressive short message, support recedes | Huge low-information headline; real copy fit |
| TY-09 | Reading column | Consistent measure, generous line-height, clear headings | Text width rigid across breakpoints |
| TY-10 | Microcopy hierarchy | Action label, hint, validation with distinct semantic roles | Placeholder as label; error inaccessible |
| TY-11 | Mixed-script pairing | Select complementary fonts by script coverage/metrics | Missing glyphs, RTL reflow, clipping |
| TY-12 | Responsive type roles | Preserve priority through bounded scaling and alternate wrapping | Desktop type merely shrunk; zoom/regression |
| TY-13 | Annotated data/diagram | Labels sized to readable actual plot, direct labeling | Tiny raster text; zoom and text alternative |
| TY-14 | Optical metadata rhythm | Small secondary date/label aligned with related item | Uppercase overuse, insufficient contrast |

## Output
List existing/proposed family and source/license status, role size/weight/line-height/measure intent, fallback, localization concerns, region emphasis and tests. Example evidence: long operational identifiers remain readable without row height churn; a headline fits at narrow sizes without hiding information. Do not assign fixed family count or minimum for all text beyond applicable accessibility and actual readability.
