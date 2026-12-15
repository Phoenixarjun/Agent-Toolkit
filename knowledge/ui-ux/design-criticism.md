# Design criticism — diagnose before prescribing

A critic is not another creative director. The goal is to find defects, preserve strengths and challenge decisions in the actual product context. Read a bounded frozen snapshot. Do not confuse personal taste with a failed user job. Audit scope first, then aggregate; when only concept/source evidence exists, do not call it rendered verification.

## Method
1. Reconstruct intent from approved brief and first-impression visible evidence. What should a user identify, decide, understand or do? Which information is essential now versus later? Compare actual and intended hierarchy. Treat persona/time-budget assumptions as hypotheses.
2. Inventory meaningful regions and the claims/actions/proof they carry. Identify duplicates, missing facts, unjustified content, unsupported representations and buried actions. Ask what would break if an element were removed; preserve legal, task, safety and accessible information. For each meaningful issue consider keep/condense/merge/relocate/re-represent/disclose/remove. Do not manufacture change. Repetition can be useful when it reorients users or enables repeated tasks.
3. Inspect actual composition at representative viewport/state: squint or grayscale can reveal weight competition, then restore color to inspect semantics. Check grouping, space, line measure, focal path, alignment, contrast, responsive reflow and optical fit. Use a simpler alternative as a comparison, not a forced aesthetic. Inspect interaction as state progression; video/frame captures help diagnose timing but cannot establish real task completion alone.
4. Examine product specificity: trace meaningful choices to task, brand, proof or intentional experience. A generic component can be necessary; a novel component can fail. Challenge ornament and pattern combinations by their cost and communication value, not their popularity. Compare actual neighboring regions and cross-page continuity.
5. Trace root cause: product/semantic → content/proof → spatial → perceptual → behavior/temporal → cinematic → technical. Use workflow's canonical cause categories when recording (and specialist owner as a refinement). A label buried by a crop may be a layout issue rather than copy. A fake save animation is a state integrity defect, not easing preference. Send one correction to owner; reject vague "make premium" instructions.
6. Distinguish observed defect (supported by artifact/task), hypothesis (requires evidence), and preference (valid alternate). Rank impact, not number of findings. Require locatable evidence and a checkable correction, preserve disagreements, avoid majority votes. A validated no-op is a good result.

## Review lenses and example tests
| Lens | Ask / test | Avoid false positive |
| --- | --- | --- |
| Semantic | Is the region necessary, right time, priority and next step? Can visitor find the key fact? | Repeated navigation or accessible summary may be useful |
| Content/proof | Is the claim precise and substantiated? Does example disclose illustrative status? | User assertions are not necessarily false; route provenance, do not invent evidence |
| Spatial | Does layout group, compare and order correctly? At narrow widths? | Dense tables and repeated cards may be ideal |
| Perceptual | Do type/color/contrast/weight support priority and identity? | Familiar font or accent is not a defect |
| Interaction | Does state match real outcome? Can user recover, interrupt, use keyboard? | Motionless controls can work well |
| Narrative/cinematic | Is sequence meaningful, skippable where needed, coherent across pages and static fallback? | Deliberate immersive brand moments can earn cost |
| Technical | Do real controls work, assets load, layout remain stable, performance budgets hold? | Headless screenshot cannot establish hardware performance or full WCAG |

## Evidence and correction
Example: "P-02/S-04, narrow 360 px, capture X: filter button is covered by sticky panel; task cannot refine results. HIGH; INTERACTION_ACCESSIBILITY / Layout; adjust panel placement and re-test keyboard/touch at 360 and desktop." Contrast with "cards look AI-generated" (unlocated, unsupported). If a card wall creates false parity, name the specific competing items and audience decision, suggest one alternative such as prioritized index, and verify the user can find the lead item. If a familiar pattern works, keep it.

Concept criticism is owned by coordinator with explicit CONCEPT_ONLY evidence; no UI critic PASS. Independent author/critic separation is required when host supports it; record degraded or not-run otherwise. Simulated visitors are not real usability research. Use actual checks where available; do not call source lint or numeric score full accessibility or UX validation. For substantial reviews, use review-rubric and existing report template; no separate reviewer agent proliferation. One correction budget per delivery loop; batch outcome-level fixes and recheck affected scope. Unresolved material defects stop readiness.
