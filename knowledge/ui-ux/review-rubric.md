# UI/UX Review Rubric

Retain the existing 0–4 scale for comparable legacy reviews: 0 broken, 1 materially weak, 2 acceptable, 3 strong, 4 exceptional for context. Use evidence and scope per dimension. NOT_TESTED and N/A are not numerical scores; no self-grading as proof, no weighted aggregate that masks a failed gate. For normal workflow prefer findings plus PASS/FINDINGS/BLOCKED per reviewed scope. Independent rubric ratings are heuristic, not measured user outcomes.

| Dimension | Evidence question |
| --- | --- |
| Task clarity | Can intended users find purpose and primary action? |
| Information hierarchy | Are important facts prominent at the right time, unnecessary ones quiet/removed? |
| Usability | Predictable, efficient, discoverable and recoverable interaction? |
| Accessibility | Actual semantics, keyboard, focus, contrast, reflow, motion and content checks? |
| Responsive behavior | Intentional adaptation, not mere shrink/stack or lost priority? |
| Visual coherence | Typography, color, spacing, shape, elevation, imagery and motion as one system? |
| Product fit | Fit audience, trust, workflow, brand and constraints? |
| Product specificity | Meaningful choices tied to this product rather than interchangeable defaults? |
| Content resilience | Realistic long/empty/loading/error/dynamic content? |
| Implementation fit | Existing architecture, functional preservation, no unnecessary complexity? |
| Evidence integrity (when applicable) | Claims, media and sample data correctly sourced/labeled? |
| Temporal/cinematic/3D (when applicable) | Actual behavior, framing, direct/static access, failure and performance evidence? |

Preserve previous legacy gate: rated task clarity, usability, accessibility and responsive behavior below 3 cannot pass. Additionally no known material requirement/claim/access/function defect may pass; required unavailable evidence means unverified, not PASS. Do not demand irrelevant criteria. Visual coherence cannot compensate for broken task. Do not interpret automated rule passes as WCAG certification. User preference alone does not establish defect. Label preferences separately (e.g., less rounding, another font, dark theme); only require change where evidence/intent/system is contradicted. `design-criticism.md` owns procedure, `anti-generic-ui.md` owns signals. The coordinator owns final delivery gate.
