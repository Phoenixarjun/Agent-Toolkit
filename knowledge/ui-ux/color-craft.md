# Color craft — construct a system, not a palette

Load when color choice or contrast is material. Reuse project palette and `typography-and-color.md`/`visual-system.md` as baseline. The following mechanics are independent of layout and style. No mandated color count or numerical allocation.

## Build from relationships
1. Observe subject and brand, surface context, media, ambient/lighting requirements, existing semantics and cultural/localization considerations. Treat associations as hypotheses rather than universal psychology. For data and status, use domain conventions and redundant encodings.
2. Establish neutral canvas/ink and separation (surface, border, overlay). Start with a functional value hierarchy; differentiate by lightness, typography and spacing. Warm/cool neutrals can bind imagery to interface. Identify one deliberate focal accent where helpful; reserve status colors and interactive states separately. A third color may strengthen a dominant/secondary pair via contrast, not automatically because it is third.
3. Choose a relationship from the recipes below; assign semantic roles, not raw hex throughout components. Map `bg`, `surface`, `ink`, `muted`, `divider`, `brand`, `on-brand`, `action`, `focus`, `success`, `warning`, `error`, `selected`, `disabled` only where needed. Add data-series tokens separately. Define hover/pressed/focus/selected, disabled and visited where relevant; no ambiguity between warning and branding.
4. Use proportional emphasis (e.g. dominant field + secondary structure + sparing accent). 60/30/10 is an optional composition heuristic, not exact pixel quota. Less color can improve salience; dashboards and multi-category data may need more. A red brand can coexist with error semantics through label/icon/shape and distinct treatment.
5. When generating shade scales, OKLCH separates perceptual lightness L, chroma C, hue H; useful for comparing shades and maintaining controlled variation. Equal L is not WCAG luminance, nor guaranteed equal contrast. Adjust L for readability, reduce C for gamut, hue only if identity/semantic consistency survives. Use actual sRGB rendering/fallback where required; inspect clipped/out-of-gamut results, alpha blending and gradient endpoints. Hex is fine when existing system suffices. Do not introduce an OKLCH dependency solely for novelty.
6. Validate rendered foreground/background pairs (including images, overlays, gradients, transparency and states). WCAG 2.2 AA normal text 4.5:1, large text 3:1, essential non-text UI/graphics 3:1 where applicable; exceptions and exact definitions from standard. Use actual colors and relative luminance, not hue or OKLCH L. Verify focus, forced colors and non-color cues. If sampling is unavailable label contrast unverified; no blanket compliance. Do not make text faint to feel premium.

## Color relationship recipes (illustrative roles, not certified palettes)

| ID | Relationship | Choose when / construction | Failure and check |
| --- | --- | --- | --- |
| CL-01 | Neutral + accent | Calm reading/operation with one focal action; neutral field, ink, one purposeful accent | Avoid accent on everything; check action/status distinction |
| CL-02 | Monochromatic | Unified identity; one hue with several lightness/chroma roles | Similar values merge; verify hierarchy/contrast |
| CL-03 | Analogous | Coherent subject palette; nearby hues with distinct lightness | Adjacent hues cannot carry category meaning alone |
| CL-04 | Complementary | Two roles need strong chromatic separation; one dominates | Equal saturated fields vibrate; soften one, test text |
| CL-05 | Split complementary | Main hue plus two restrained supporting hues | Competing accents; reserve only necessary roles |
| CL-06 | Triadic | Expressive identity with clear relative dominance | Three equal saturations flatten focus; separate values |
| CL-07 | Warm/cool neutrals | Material or photography-led visual identity | Colored grays may tint proof; keep evidence accurate |
| CL-08 | Duotone | Editorial image treatment or illustration, not raw evidence | Misleading recolor; retain authentic product reference |
| CL-09 | Achromatic + signal | Operations, industrial/editorial precision; grayscale with semantic signals | Missing meaning without color; add text/icons |
| CL-10 | Dark chromatic base | Intentional dark identity or context; measured dark surfaces and lighter ink | Neon/faint gray fatigue; test states and real media |
| CL-11 | Tonal surface ladder | Layered UI with subtle neutral/brand tints | Layers visually collapse; use border/position when needed |
| CL-12 | Categorical data | Distinct unordered categories, accessible labeling and shape/pattern | Too many series; group/filter, direct labels |
| CL-13 | Sequential data | Ordered magnitudes, monotonic lightness and legend | False order or clipping; verify values/scale |
| CL-14 | Diverging data | Meaningful midpoint (e.g. delta around zero), two ramps | Arbitrary midpoint biases reading; explain and verify |
| CL-15 | Semantic-only palette | Regulated/high-frequency tasks where color mainly communicates state | Do not assume red/green recognizable alone |
| CL-16 | Local scene accent | One scene or media region earns an accent, rest uses base grammar | Accents accumulate; compare whole-page hierarchy |

Example: graphite/white/vermilion may suit a precise industrial subject when proof and brand support it. Verify red against each background, keep red error distinguishable, choose restrained size for accent. Do not apply that palette merely because the product is industrial. For a user's preferred blue, compare the role-specific choice rather than claim red converts better without evidence.

## Handoff
Record role, proposed actual value or existing token, on-color, states/theme variants, contrast pairs, rationale, and tests pending. Typography and background image crops may change contrast; coordinate with Layout/Visual Craft. Do not put unvalidated palette literals into production as certified values.
