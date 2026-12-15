# Design Review

Use for scoped concept or actual rendered review. This template does not confer reviewer independence or permission to edit. Only actual evidence may be recorded as observed.

```yaml
snapshot_id:
candidate_id:
intent_match:
status: PASS
artifact_status: RENDERED
review_mode: INDEPENDENT
viewports_reviewed: []
states_reviewed: []
checks_performed: []
not_tested: []
active_lenses: []
references_used: []
task_outcome:
first_impression:
```

- status — or FINDINGS / BLOCKED
- artifact_status — or CONCEPT_ONLY / SOURCE_ONLY
- review_mode — or DEGRADED_SINGLE_CONTEXT / NOT_RUN

## Findings
| ID | Severity | Area/location | Evidence ID and observation | Affected job/impact | Cause owner | Disposition | Minimum correction | Verify |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Disposition: OBSERVED_DEFECT, HYPOTHESIS or PREFERENCE. Severity: BLOCKER, HIGH, MEDIUM, LOW, PREFERENCE. Distinguish observed scope from uncertainty; don't assign low severity to a missing check. Preserve strengths and meaningful disagreements. Record no-change when warranted.

## Rubric (when requested; NOT_TESTED / N/A allowed)
| Dimension | Score 0–4 or status | Evidence |
| --- | --- | --- |
| Task clarity | | |
| Information hierarchy | | |
| Usability | | |
| Accessibility | | |
| Responsive behavior | | |
| Visual coherence | | |
| Product fit | | |
| Product specificity | | |
| Content resilience | | |
| Implementation fit | | |
| Evidence integrity (if relevant) | | |
| Temporal/cinematic/3D (if relevant) | | |

Generic-pattern risk: none / low / medium / high, reason and scope. Strongest and weakest grounded decisions (or None). Residual uncertainty, actual verification and missing evidence. Coordinator records acceptance and bounded repair; no automatic scope expansion. Concept cannot receive rendered PASS.
