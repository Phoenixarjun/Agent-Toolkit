# UI/UX Execution Paths

Load only when the collaboration path is material or when an experiment is requested. This reference defines collaboration mechanics; the active parent workflow owns execution, facts, budgets and authorization.

## Independent controls

- Operation: CREATE, REFINE, REDESIGN or AUDIT (what changes, if anything).
- Path: FREE (default; delegate reversible choices) or EXPERIMENTAL (user participates in selecting a direction).
- Depth: focused, standard, comprehensive (cost and scope).
- Creative latitude, motion and density calibrate the experience. EXPERIMENTAL is not a requirement for novelty.
- Authorization: REPORT_ONLY, PROTOTYPE_ONLY, AUTHORIZED_BUILD. The path cannot grant permission or promote an artifact to production.

## FREE

Use the project brief and relevant specialists; compare meaningful alternatives internally only when the decision warrants it. Choose the strongest contextually appropriate direction; document rationale, assumptions and rejected major alternative if relevant. Do not ask for visual preferences unnecessarily. Use Grill Me only for consequential user-owned ambiguity. Carry out authorized work, then inspect and critique. Stop if no meaningful change is warranted.

## EXPERIMENTAL

Trigger when the user requests options/prototypes, wants to choose an aesthetic or layout, or explicitly asks to explore. Do not default to full-site prototypes. If the user only asked for a color comparison, compare that axis on a representative section. Establish scope, decision axis, prototype permission, allowed output location, constraints and cost ceiling before generating alternatives. If scope/permission is missing, propose textual or wireframe alternatives and request the one necessary decision through the parent.

For a consequential comparison, first state the user's decision, what differs, and one observation that would favor each option. For pricing, ask a visitor to find the renewal cost before committing. Compare whether the correct amount and period can be found without opening unrelated details. Report a tie if evidence is inconclusive. Pure aesthetic comparisons may use stated preference alone.

1. **Shared invariant brief.** Freeze the audience, tasks, factual content/claim IDs, must-preserve behaviors, accessibility target, representative widths and meaningful interactions. If comparing information architecture, explicitly declare the different ordering/representation being tested and hold other variables steady. Missing proof uses a labeled evidence-needed slot or is omitted; never insert persuasive fake numbers or testimonials. Use explicit sample data only if authorized and clearly labeled. A prototype must not impersonate a live service or imply functionality it lacks.
2. **Choose experiment axes.** Reuse `specialist-development.md` for active visual/motion/cinematic assignments; preserve invariant fragments rather than spawn all agents for every candidate. Hold structure, content and behavior constant for visual experiments. Keep geometry fixed for color alone. For typography record natural wrapping and height changes, testing translated text and controls in both directions. For motion-only, keep the actual actions and state semantics equivalent. A cinema prototype requires direct/static access and honest media; no mandatory 3D or external tools. `STRUCTURE`, `VISUAL_SYSTEM`, `INTERACTION`, or `INTEGRATED_DIRECTION`. For a focused comparison change one axis where practical. For broad concept work, alternatives can differ structurally in narrative, proof, composition and character, but explain the differences. Avoid trivially recolored clones unless color is the stated axis. Keep useful alternatives only; do not create filler candidates.
3. **Build bounded previews.** Default two meaningful candidates, at most three in one round unless the user expands the budget. Reuse shared local assets and content with permission. Each alternative must be accessible via a stable preview path and should have equivalent fidelity. Default to self-contained HTML with CSS and minimal JS or a shared local stylesheet/script if it reduces duplication. Produce `index.html` comparison entry and `direction-a.html`, `direction-b.html` (optional `direction-c.html`) inside the authorized experiment directory. Existing project conventions can replace these names. No overwrite of production `index.html`, no product route edits, no install/deployment/network calls or form submissions unless separately authorized. Use local/inert demo interactions with labels for simulation. Provide a simple direct-open alternative if no local server is needed. A full application flow may require sandboxed project-native previews instead of misleading static HTML; disclose unimplemented behaviors.
4. **Evaluate before presentation.** Inspect each comparable preview at representative desktop and mobile widths when possible, using the same content and constraints. Evaluate task clarity, hierarchy, evidence, accessibility signals, responsiveness, implementation cost and distinctiveness. Preserve viable alternatives; label blocked/nonconforming ones and why. Use actual render evidence where available. Do not pretend screenshots or independent reviewers were produced; textual/wireframe review is weaker and marked accordingly.
5. **Present a decision.** Describe the meaningful differences, risks, constraints and recommendation in plain language. Ask user to select, reject, or specify bounded elements to combine. Do not offer incompatible parts as arbitrarily mixable. User aesthetic preference is valid within constraints, not proof of user outcomes. If a preference conflicts with a required function, legitimate brand rule, accessibility or trust goal, show the conflict and offer a feasible compromise. If a claim is misleading/contradicted, don't publish it. If the evidence is inconclusive about an aesthetic choice, say so.
6. **Refine and freeze.** Default at most two exploration rounds, with scope changes explicitly authorized. Retain one accepted candidate/direction and record precise decisions in the Design Brief. An explicit choice ends exploration, not necessarily authorizes product-source changes. A hybrid is a new direction; recheck coherence, task and constraints. No silent automatic selection if human selection was requested. Return `AWAITING_SELECTION` or `NEEDS_USER` when appropriate.
7. **Authorized build.** Only after the owner records production write scope, translate the selected design into the target stack using existing workflow. Prototype code is reference material, not guaranteed production code. Reuse actual implementation primitives; test functional preservation, real content, responsive behavior and accessibility. Do not ship experimental junk or unapproved assets.

### Optional experiment record (in the existing Design Brief)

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
      observation_favoring_candidate:
      path:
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

Candidate states include CONCEPT_ONLY, PROTOTYPE_ONLY, RENDERED_PREVIEW and BLOCKED.

A missing renderer may still allow a textual or HTML candidate, but `RENDERED_PREVIEW` requires actual inspection. A selection is not human usability testing. Do not use user votes, model scores or generated previews as evidence of conversion, production performance or accessibility conformance.
