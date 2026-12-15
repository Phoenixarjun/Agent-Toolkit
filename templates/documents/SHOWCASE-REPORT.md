# Product Showcase — Direction / Audit Report

Use for CONCEPT, AUDIT or authorized implementation handoff. Fill only applicable fields. Record evidence, not plausible-looking fictional details. Preserve Section → Layout → Page order. Audience perspectives are simulated heuristics unless actual human testing occurred. Read-only reporting and scoped prototypes do not authorize product changes. Reference the coordinator's fact ledger and Design Brief rather than duplicating records.

## 1. Decision summary

```yaml
report_version: "1.3"
mode: CONCEPT
operation: CREATE
path: FREE
execution: REPORT_ONLY
status: REPORT_READY
scope:
primary_visitor_job:
primary_action:
recommended_decision:
critical_findings: []
approval_required_for:
design_brief_ref:
```

- mode — CONCEPT | AUDIT | AUTHORIZED_BUILD (handoff)
- operation — CREATE | REFINE | REDESIGN | AUDIT
- path — FREE | EXPERIMENTAL
- execution — REPORT_ONLY | PROTOTYPE_ONLY | AUTHORIZED_BUILD
- status — REPORT_READY | AWAITING_SELECTION | IMPLEMENTED_VERIFIED | IMPLEMENTED_UNVERIFIED | NEEDS_USER | BLOCKED

State pages/routes, capture/revision, preserve decisions, intended changes. A report is not approval to implement.

## 2. Product understanding and evidence

| ID | Fact, differentiator or claim | Evidence status | Source/proof asset | Limitation |
| --- | --- | --- | --- | --- |
| | | VERIFIED / USER_PROVIDED_UNVERIFIED / HYPOTHESIS / UNKNOWN | | |

Audience/task and product/substitute context, brand, next action, proof and gaps. Separate factual claims, propositions, hypotheses and clearly labeled illustrations; user approval is not independent verification.

## 3. Inspection scope and coverage

| Page ID | URL/route or concept | Version/time | Sections checked | Viewports checked | Interactions checked | Gaps |
| --- | --- | --- | --- | --- | --- | --- |
| | | | | | | |

```yaml
browser_rendering: UNAVAILABLE
source_inspection: UNAVAILABLE
ui_critic: NOT_RUN
content_verifier: NOT_RUN
audience_instances_requested:
audience_instances_completed:
review_snapshot_id:
```

- browser_rendering — VERIFIED | UNAVAILABLE | NOT_APPLICABLE
- source_inspection — VERIFIED | UNAVAILABLE | NOT_APPLICABLE
- ui_critic — INDEPENDENT | NOT_RUN | DEGRADED_SINGLE_CONTEXT
- content_verifier — INDEPENDENT | DEGRADED_SINGLE_CONTEXT | NOT_RUN

Do not mark source-only, static comps or generated imagery as rendered validation.

## 4. Pass S — Section-by-section analysis

| Page / section ID | Message | Visitor purpose | Proof/action | Weakness or strength | Evidence ref | Recommended change | Finding ID |
| --- | --- | --- | --- | --- | --- | --- | --- |
| | | | | | | | |

Include actual relevant excerpts, label proposed regions, reference Experience Blueprint priorities and disposition (KEEP/CONDENSE/MERGE/RELOCATE/DISCLOSE/REMOVE/ADD). For substantive rewrites provide proposed headline/copy, proof slot and action wording as applicable, or explicit evidence-needed gap. No required stock section names.

## 5. Pass L — Layout-by-layout analysis

| Page / layout ID | Sections and viewport | Composition/hierarchy | Spacing/type/color/media | Motion/interaction | Evidence | Problem/strength | Direction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| | | | | | | | |

Connect generic patterns to failed user jobs. Reference selected layout pattern IDs, geometry, alternative when material, wide/narrow transformations and motion constraints. Common components are not automatically defects.

## 6. Pass P — Page-by-page synthesis

| Page ID | First impression / intended job | Narrative progression | Trust/proof sequence | Actions/navigation | Page decision | Section/layout refs |
| --- | --- | --- | --- | --- | --- | --- |
| | | | | | | |

After individual pages, cross-page journey/consistency, gaps and route transitions within scope; do not claim unseen areas complete.

## 7. Content and claim audit

| Location | Exact claim | Classification | Evidence ID | Risk | Correction or evidence request |
| --- | --- | --- | --- | --- | --- |
| | | SUPPORTED / USER_ASSERTED / UNVERIFIED / CONTRADICTED / NONFACTUAL_OPINION | | | |

Use the ledger's publication decision/qualification when appropriate. No fabricated numbers, guarantees, logos, testimonials or proof. Flag material missing qualification.

## 8. Independent and simulated perspectives

| Reviewer | Isolation | Observed artifact | What understood | Friction/strength | Evidence IDs | Uncertainty |
| --- | --- | --- | --- | --- | --- | --- |
| Content verifier | | | | | | |
| UI critic (rendered only) | | | | | | |
| Audience evaluator A (simulated) | | | | | | |
| Audience evaluator B (simulated) | | | | | | |
| Audience evaluator C (optional) | | | | | | |

State distinct audience arrival tasks, familiarity, objections. Concept feedback has weaker evidence than rendered inspection. Preserve disagreements; no claims of real interviews or conversion.

## 9. Reconciled findings and action plan

| ID | Severity | Page/section/layout | Evidence + affected job | Cause owner | Change | Verification | Decision |
| --- | --- | --- | --- | --- | --- | --- | --- |
| | BLOCKER / HIGH / MEDIUM / LOW / PREFERENCE | | | PRODUCT_POSITIONING / CONTENT / PROOF / VISUAL_HIERARCHY / INTERACTION_ACCESSIBILITY / TECHNICAL | | | ACCEPT / REJECT / NEEDS_EVIDENCE |

Choose NO_REDESIGN, TARGETED_REFINEMENT or JUSTIFIED_REDESIGN. Explain conflicts, preserved strengths, actual outcomes and assumptions. Style preference alone is not a blocking defect.

## 10. Detailed redesign reference

For each affected section: ID, observed problem/user objective, recommended content/claim/action or unchanged content, evidence requirement, composition and adjacent relationships, selected pattern and alternative where meaningful, typography/color/imagery/motion rationale, responsive and accessible fallback, product-specific reason. Reference one coherent direction and up to three structurally distinct options if justified/requested. Do not invent mandatory sections. Optional visuals explicitly identify RETRIEVED_REFERENCE, GENERATED_CONCEPT, EDITABLE_PROTOTYPE, REAL_IMPLEMENTATION_SCREENSHOT or TEXTUAL_WIREFRAME, provenance/license and intended principle. A mockup is not validated code. Reference selected visual, motion and cinematic pattern IDs and applicable specialist fragments in the shared Design Brief. Record specific rejected alternatives, static/narrow fallback, storyboard vs actual render, truthful media provenance and unresolved Web 3D feasibility and scene plan. Include actual motion/interaction tests and performance observations only when performed.

## 11. Experiment (only when EXPERIMENTAL)

| Candidate | Scope/axis | Path or concept reference | Meaningful differences | Inspection evidence/limits | Trade-offs |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

Shared facts/constraints, recommendation, user selection (pending/accepted/rejected), refinement budget, approved experiment path, product build scope separately (or not authorized). Report AWAITING_SELECTION if selection remains. Do not imply a preferred candidate is empirically superior unless tested.

## 12. Execution and verification (authorized build only)

```yaml
approval_record:
approved_direction:
allowed_paths: []
required_preservations: []
implementation_executor:
implementation_diff_or_revision:
checks_actually_run: []
scene_asset_and_runtime_checks: []
performance_environment_and_observations: []
rendered_mobile:
rendered_desktop:
keyboard_and_accessibility:
reduced_motion:
links_forms_handlers_preserved:
ui_critic_result:
code_review_result:
unverified_checks: []
```

Without build authorization, state NO PRODUCT SOURCE CHANGES AUTHORIZED OR PERFORMED; record any explicitly authorized prototypes separately.

## 13. Final status and decision requested

Status, scope completed, strongest product-specific decision, top corrections and expected outcome (not claimed measured uplift), what stays, reference directions, actual reviewer isolation, validation performed, limitations, selection/approval choices, next safe step.
