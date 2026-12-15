# Design Brief — Shared Decision and Handoff Record

Fill only applicable sections in this existing template. Keep as task context for small work; persist one coordinator-owned record only in an authorized output location. Each specialist returns a bounded fragment using the same snapshot and region IDs; avoid seven redundant documents. For Product Showcase, reuse its authoritative fact/evidence ledger and report by reference, not duplicate fact stores. Null/omitted values indicate unknown or not applicable, never invented data.

```yaml
snapshot_id:
scope:
operation: CREATE
path: FREE
depth: STANDARD
authorization: REPORT_ONLY
allowed_paths: []
product:
surface:
surface_purpose:
secondary_surface_purposes: []
primary_user:
primary_job:
secondary_jobs: []
business_goal:
trust_level: normal
brand_character: []
creative_latitude: 1
motion_level: 1
information_density: balanced
device_priority:
accessibility_target: WCAG 2.2 AA
existing_system:
technical_constraints: []
content_constraints: []
must_preserve: []
must_avoid: []
assumptions: []
unresolved: []
evidence_ledger_ref:
success: []
validation:
  viewports: []
  interactions: []
  arrival_task:
  observable_outcome:
  adverse_state:
  affected_claim_ids: []
  accessibility: []
```

- operation — CREATE | REFINE | REDESIGN | AUDIT
- path — FREE | EXPERIMENTAL
- depth — FOCUSED | STANDARD | COMPREHENSIVE
- authorization — REPORT_ONLY | PROTOTYPE_ONLY | AUTHORIZED_BUILD
- trust_level — low | normal | high | regulated

## 1. Experience Blueprint (Product Designer)

```yaml
audience_jobs:
  - id:
    arrival_context:
    job_or_decision:
    priority:
    familiarity_and_consumption_context:
    evidence_or_hypothesis:
    success_criterion:
information_architecture:
  - region_id:
    surface_or_parent:
    purpose:
    audience_job_ids: []
    question_or_action:
    depends_on: []
    simultaneous_group:
    priority: ESSENTIAL
    attention: PROMINENT
    exposure: INITIAL
    placement_requirement:
    content_requirements: []
    claim_ids: []
    evidence_requirements: []
    communication_medium:
    medium_constraint: PREFERRED
    actions: []
    must_survive: []
    rationale:
disposition:
  - source_or_region_id:
    operation: KEEP
    reason:
    destination_or_alternative:
    preserve_facts_and_actions: []
```

- priority — ESSENTIAL | SUPPORTING | CONTEXTUAL | OPTIONAL
- attention — IMMEDIATE | PROMINENT | NORMAL | QUIET
- exposure — ALWAYS_AVAILABLE | INITIAL | ON_DEMAND | CONTEXT_TRIGGERED
- medium_constraint — REQUIRED | PREFERRED | OPEN
- operation — KEEP | CONDENSE | MERGE | RELOCATE | DISCLOSE | REMOVE | ADD

No mandatory section names or order. `depends_on` encodes semantic requirements; `simultaneous_group` expresses necessary parallel context. An urgency requirement is not a font-size instruction. Evidence requests describe what should substantiate a claim rather than assume an asset exists.

## 2. Evidence decisions (coordinator-owned or ledger references)

```yaml
claims:
  - claim_id:
    exact_claim:
    source_ids: []
    source_date:
    source_context:
    status: UNKNOWN
    review: UNVERIFIED
    content_kind: FACTUAL
    scope_and_limits:
    publication: OMIT
    public_qualification:
    user_publication_approval:
```

- status — VERIFIED | USER_PROVIDED_UNVERIFIED | HYPOTHESIS | UNKNOWN
- review — SUPPORTED | USER_ASSERTED | UNVERIFIED | CONTRADICTED | NONFACTUAL_OPINION
- content_kind — FACTUAL | ILLUSTRATIVE | OPINION
- publication — USE | QUALIFY | OMIT | REQUEST_EVIDENCE

Use `evidence_ledger_ref` with IDs instead of duplicating entries when an existing ledger owns these. Explicitly label illustrative data. No contradicted or misleading claims may be published. User approval is not independent verification.

## 3. Layout plan (Layout Architect)

```yaml
layout_plan:
  snapshot_id:
  candidate_id:
  scope:
  status:
  macro:
    landmarks_and_navigation:
    reading_path:
    shared_alignment_and_measure:
    region_relationships:
    rhythm_and_focus:
  regions:
    - region_id:
      pattern_ids: []
      rationale:
      alternative_if_material:
      wide:
      narrow:
      intermediate_if_material:
      component_constraints: []
      reading_focus_order:
      proof_slots: []
      state_constraints: []
      responsive_risks: []
  preserve: []
  unresolved: []
motion_handoff:
  - region_id:
    spatial_relationships:
    focus_and_transition_boundaries:
    persistent_sticky_constraints:
    cannot_obscure: []
    static_and_mobile_fallback:
    open_behavior_decisions: []
```

Record concrete geometry/behavior constraints rather than vague aesthetics. Motion timing and implementation belong downstream. Regions may repeat appropriate compositions; no variation quota.

## 4. Design direction (coordinator and downstream craft)

```yaml
design_direction:
  composition:
  typography:
  color:
  shape_and_depth:
  imagery:
  motion:
  distinctive_hook:
```

One-sentence direction: Describe a specific design grounded in the product/user job. State non-goals and what stays unchanged. Fill only the applicable specialist fragments below. Each uses the same snapshot/region IDs and candidate ID when comparing alternatives; no duplicated fact stores. Web 3D engineering is conditional.

### 4a. Visual plan (Visual Craft Designer)

```yaml
visual_plan:
  snapshot_id:
  candidate_id:
  status:
  thesis:
  pattern_ids: []
  alternatives_and_rejections: []
  palette_roles:
    - role:
      token_or_proposed_value:
      on_color:
      state_theme_variants:
      rationale:
      contrast_pairs_to_test: []
  typography_roles:
    - role:
      family_or_existing_token:
      weight_size_line_height_measure_intent:
      fallback_locale_and_loading:
  detail_and_imagery_grammar:
  region_emphasis:
    - region_id:
      intended_focal_relationship:
      treatment_pattern_ids: []
      asset_and_crop_or_alt_intent:
  preserve: []
  responsive_locale_risks: []
  revision_requests: []
  validation_targets: []
  unresolved: []
```

### 4b. Motion plan (Interaction & Motion Designer)

```yaml
motion_plan:
  snapshot_id:
  candidate_id:
  status:
  grammar:
    duration_easing_roles:
    mechanism_and_property_ownership:
    performance_budget:
  interactions:
    - region_id:
      action_id:
      purpose:
      pattern_ids: []
      alternative_and_reason:
      state_truth_source:
      trigger_precondition:
      legal_states_and_transition:
      visual_target_timing_or_progress:
      interrupt_cancel_retry_cleanup:
      focus_announcement_keyboard_touch:
      layout_constraints:
      reduced_static_narrow_fallback:
  section_route_transitions: []
  cinematic_mapping:
    beat_ids: []
    discrete_or_progress_anchors:
    reverse_jump_restore_resize:
  static_no_effect_decisions: []
  revision_requests: []
  validation_targets: []
  unresolved: []
```

### 4c. Cinematic plan (conditional Cinematic Experience Director)

```yaml
cinematic_plan:
  snapshot_id:
  candidate_id:
  status:
  purpose_and_rationale:
  visual_thesis_ref:
  medium_and_alternative:
  asset_provenance_and_limits: []
  pattern_ids: []
  beats:
    - beat_id:
      region_id:
      evidence_ids: []
      message:
      subject_framing_viewpoint:
      camera_or_object_intent:
      lighting_material_mood:
      start_end_anchors:
      transition_intent:
      text_safe_area:
      hold_skip_direct_access:
      reduced_static_narrow_fallback:
  motion_3d_handoff:
  feasibility_questions: []
  revision_requests: []
  validation_targets: []
  unresolved: []
```

- status — READY | READY_WITH_ASSUMPTIONS | STATIC_ALTERNATIVE | NEEDS_USER | BLOCKED

A director's storyboard is not a render or an animation implementation. Record actual 3D engineering availability and technical plan when relevant; planning is not implementation. Actual verification evidence belongs in validation/review, not a specialist's design claim. `revision_requests` identify owner, affected IDs, conflict, minimum revision, consequence and checks. For absent specialists omit fragments or record NOT_NEEDED/DEGRADED_SINGLE_CONTEXT in the coordinator's decisions.

### 4d. Scene plan (conditional Web 3D Engineer)

```yaml
scene_plan:
  snapshot_id:
  candidate_id:
  status:
  region_ids: []
  rationale:
  medium_and_alternative:
  assets:
    - asset_id:
      source_and_license:
      evidence_status:
      units_axes_pivot:
      optimization_and_fidelity:
  scene_graph_and_resource_owner:
  beat_or_interaction_mapping: []
  camera_projection_pose_target_aspect:
  materials_lighting:
  renderer_and_version:
  loader_decoder_support:
  progress_input_contract_ref:
  lifecycle:
  fallback_static_no_gpu_reduced_motion:
  proposed_budgets: []
  validation_targets: []
  revision_requests: []
  unresolved: []
```

Record budgets with units, target device, measurement method and approved rationale; no invented measurements. Use the existing validation record for observed results. The Motion Designer owns event/progress and domain state; cinematic director owns creative beats; technical specialist owns scene plan. Only authorized executor writes assets/code.

## 5. Experiment (only EXPERIMENTAL)

```yaml
experiment:
  id:
  axis:
  snapshot_id:
  allowed_output_dir:
  direction_limit: 2
  round_limit: 2
  shared_invariants: []
  candidates:
    - id:
      path:
      observation_favoring_candidate:
      decision_hypothesis:
      meaningful_differences: []
      review_evidence: []
      risks: []
      status: CONCEPT_ONLY
  recommendation:
  user_selection:
  rationale:
  approved_build_scope: []
```

- status — CONCEPT_ONLY | PROTOTYPE_ONLY | RENDERED_PREVIEW | BLOCKED

## 6. Decisions and completion

Record author/owner, snapshot, decision, affected region IDs, rationale, evidence or assumption, and acceptance state for consequential decisions. Include unresolved blockers, permitted next step, actual checks and limitations. Distinguish concept from rendered evidence and simulated from real user research. Use existing Design Review and Showcase Report for detailed review/reporting rather than duplicating their structures here.
