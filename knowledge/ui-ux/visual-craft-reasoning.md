# Visual craft — decision method

Load for substantial visual choices. This is a reasoning reference, not a preset gallery. Surface modes and styles are contextual priors; neither determines success. References: existing intent/archetypes, visual-language, typography-and-color, visual-system, WCAG guidance; named books in SOURCES.md are inspiration, not reproduced content.

## Perceptual reasoning loop

- **Ground:** use actual subject, trust, user's reading/operating context, proven content, semantic importance and existing visual authority. State a falsifiable visual thesis: e.g. operator can distinguish current incident from background history; a reader can follow a long argument without scanning unrelated controls. Do not equate luxury with dark or innovation with neon.
- **Diagnose:** inspect at normal size, grayscale/low-detail (squint) and with actual content. Is weak hierarchy caused by equal area, type weight, contrast, grouping, or an unnecessary region? Send semantic errors to Product Designer and geometry errors to Layout. Do not add color to compensate for redundant content. Squint test is a heuristic, not accessibility measurement.
- **Select:** if style is open, retrieve `visual-style-index.md`; choose one coherent visual grammar and compatible treatments. Compare one less ornate option and, for meaningful high-cost choice, one distinct alternative. First reject hard conflicts (legibility, brand, task, accessibility, missing proof, asset/performance constraints). Then compare fit, perceptual clarity, identity, cost and maintainability. Record why each major choice fits. No numeric taste score or fixed industry mapping.
- **Synthesize:** establish roles (canvas, ink, surface, accent, interactive, semantic states, data), type roles, spatial rhythm with Layout, borders/radii/elevation, illustration/photography/icon grammar, one meaningful signature if appropriate. Use existing tokens before inventing. Design system authority wins unless scope changes. Do not introduce three fonts or colors merely to satisfy a formula; additional roles may be needed for data or accessibility.
- **Challenge:** remove an effect and ask what changes. Test whether a different product could use the same exact design without alteration. Genericness matters when it loses meaning, not because a font or component is common. Keep accessible brand-specific identity. Verify CTA salience without making every control primary. Check busy/quiet rhythm at page level; repeated tasks may need uniformity.
- **Validate:** with real render and actual content, test dark/light where supported, state contrast, 320px reflow where applicable, zoom, locale, focus, text resize, loading and missing media. Use image/typography evidence, not source class names. If preview unavailable, state limitations and provide checks. Never use simulated user feedback as conversion evidence.

## Selection examples (transferable, not templates)

| Situation | Diagnosis and decision | Reject and why | Observe |
| --- | --- | --- | --- |
| Dense monitoring table with real alerts | Low-chroma surfaces and consistent numeric alignment; color reserved for meaningful states | Hero-scale headings, glow/status color as sole signal | Active alerts recognizable, sortable data stable, focus visible |
| Product material or physical detail matters | Use honest close imagery, restrained frame and accent sampled from approved product | Generic glossy synthetic scene posing as proof | Crop preserves relevant details; price/actions still clear |
| Reading-heavy publication | Typographic roles, readable measure, consistent article rhythm | Cards around every paragraph; low-contrast decorative type | Long headings, line wrapping, zoom and navigation work |
| Youth-focused expressive campaign with approved character | One loud typographic or material signature, clear controls and quiet support | Enforce a conservative dashboard aesthetic merely by habit | Message understood, accessible states, limited competing focal elements |
| Existing UI looks generic but works | Identify actual product-specific weak cues; preserve functioning system and change only affected visual treatments | Entire palette/layout rewrite to prove activity | Baseline behavior, scope and coherence preserved |

## Preference versus requirement
Explicit user preference may guide selection, but do not invent psychological claims about colors or demographic preferences. If preference conflicts with actual constraint, identify exact failing pair/state or task, offer a compatible treatment and record decision. For uncertain, reversible taste choices compare equivalent variants only when EXPERIMENTAL or explicitly asked. In FREE resolve internally. Read `execution-paths.md` through coordinator; no extra prototypes/production edits from specialist. State evidence level: observed, assumption, proposal or tested.
