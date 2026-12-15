# Experience and Information Architecture

Load when a product designer must decide necessary information, sequence, priority, actions, evidence and disclosure. This general-purpose reference supplements existing `intent-and-archetypes.md` and `showcase-narrative.md`; latter owns persuasive narrative/proof examples. This is not a marketing template or an agent contract.

## 1. Establish audience jobs, not stereotypes

Capture entry trigger, intended task/decision, familiarity, usage frequency, device/environment, stakes, friction, constraints, information available and success. Use real research, analytics or user reports only if available and scoped; inferred behaviors are hypotheses. Do not create fictional demographic personas as evidence. Prioritize audience jobs by consequence and product scope. A returning operator, first-time learner and buyer may need distinct entry points or disclosure, not separate cosmetic sites.

Align user objective with the owner's legitimate goal. Example: a buyer needs compatibility, cost and confidence; a store needs a well-informed purchase. If these conflict (e.g. hide fees to increase conversion), favor truthful and usable decision-making. A surface's immediate job may differ from its product category: product docs READ, checkout OPERATE/PERSUADE, campaign PERSUADE/EXPERIENCE. Use multiple modes only where they explain meaningful regions.

## 2. Information placement is a dependency problem

For each task or visitor decision, identify the question/action, prerequisites, evidence, order constraints and next step. Choose placement based on when the answer changes a decision, not habitual section names. Some tasks need simultaneous comparison, persistent status or immediate recovery rather than a linear scroll. Use a sequence for dependencies, a persistent region for repeated context and parallel representation for simultaneous inspection.

Separate four axes:

| Axis | Values and meaning |
| --- | --- |
| Semantic priority | ESSENTIAL (task/decision-critical), SUPPORTING, CONTEXTUAL, OPTIONAL |
| Attention | IMMEDIATE (must be noticed now), PROMINENT, NORMAL, QUIET |
| Exposure | ALWAYS_AVAILABLE, INITIAL, ON_DEMAND (explicit affordance), CONTEXT_TRIGGERED |
| Placement | Before a dependent decision/action, alongside related information, persistent utility, or a discoverable secondary route |

Attention is not font size. A short high-severity warning can be immediately visible without dominating the entire viewport. Preserve urgency when reflowing. Use one coherent primary task focus where feasible, without imposing one-CTA or one-focal-element quotas on multi-task tools. Design for initial comprehension, scanning and investigation when relevant; no fixed time limits or universal reading patterns. Explicit labels and information scent should predict what a user finds next. Do not hide critical prerequisites, legal terms, costs, warnings or actions behind hover, animation or unnecessary clicks.

## 3. Necessity and subtraction

For each meaningful region or control, ask: which job does it advance; is the information unique or useful at this moment; what happens if it is removed; is its prominence proportional; does its form carry meaning or simply decorate? A brand expression or experiential moment can be valid when it serves the agreed purpose without impairing tasks.

Choose a disposition: KEEP, CONDENSE, MERGE, RELOCATE, DISCLOSE, REMOVE or ADD. Capture source ID, proposed action, reason, destination/alternative and what facts/actions must survive. Preserve discoverability when moving material; never remove active controls, truthful required qualifications, legal notices, access paths or required records without explicit authority and an alternative where needed. Repeated controls or labels may support wayfinding or recovery; test their role before removing. A concise page is not automatically a successful one. Assess importance and information loss, not word-count targets. When existing UI satisfies the intended job, no change is a valid outcome.

## 4. Evidence and claims

First decide whether a claim or visual proof is necessary; do not solicit metrics to fill a template. For a material factual claim, record its exact wording, source identifier, supplied date/context, claim scope, evidence status and decision to publish, qualify, omit or request evidence. Reuse the showcase ledger where it exists rather than duplicating it.

Canonical evidence statuses (match the existing showcase ledger; extended conditions are reviews, not replacement statuses):

- VERIFIED: source evidence independently substantiates the actual claim within its scope; record source/limits. A screenshot proves only what is observable, not unmeasured performance.
- USER_PROVIDED_UNVERIFIED: explicitly user-supplied assertion without independent substantiation. Document provenance, ask for needed evidence, and record publication approval if the owner explicitly chooses to use it. Only use when lawful, appropriate and not misleading; qualify publicly when necessary. Internal notes must never imply independent verification.
- HYPOTHESIS: proposed or future outcome, clearly separated from current capabilities.
- UNKNOWN: missing facts; do not fill by invention.

Keep claim review classification separate (`SUPPORTED | USER_ASSERTED | UNVERIFIED | CONTRADICTED | NONFACTUAL_OPINION`, matching existing verifier). A contradicted claim is not published until resolved. If a regulated, high-stakes or materially misleading claim requires independent evidence, omission/qualification is necessary even if the owner says to trust them. A fabricated statistic, customer count, benchmark, quote, credential, rating, compliance mark or product capability must never be presented as real. Explicit illustrative content is a separate content kind, visibly labeled where confusion is possible; no demo data in an unlabeled live trust or pricing context.

Check definitions, denominator, measurement window, population, exclusions, freshness, source relevance and whether inference exceeds evidence. Example: 99% successful completion needs the actual measured definition, sample and time period, not merely a screenshot of an unrelated report. If the claim is not needed, omit. If material but unresolved, ask a focused question via coordinator or provide a non-claim alternative (e.g. actual demonstrable mechanism, scoped factual explanation).

Proof selection is a communication requirement: authentic screenshot for visible behavior, concrete diagram for relationships, scoped case evidence for outcomes, actual specification or trusted source for compatibility, clearly labeled example for education. A demo is not proof of production reliability. Do not select a 3D effect simply because it looks impressive. Layout and craft own its realization. Cite primary/authorized material; keep sensitive data out of public preview.

## 5. Global examples (illustrative, not templates)

| Surface job | Required decision/context | Reasonable placement | Failure to avoid |
| --- | --- | --- | --- |
| Complete a checkout | Total cost, item details, fulfillment, action and errors | Alongside review and before commitment; errors near affected fields | Hide fees or force narrative detour |
| Resolve a network incident | Severity, affected systems, evidence, recovery actions | Persistent context and adjacent detail; urgent changes immediately perceivable | Equal-weight decorative cards; hide urgent state below fold |
| Learn an API task | Prerequisites, exact steps, actual examples, errors | Prerequisites before steps; examples adjacent; troubleshooting discoverable | Marketing CTA before task instructions |
| Evaluate a service | Proposition, constraints, credible proof, appropriate contact/action | Proof where the objection occurs; next action when useful | Invented metrics, obligatory testimonials or generic claims |
| Explore a creative experience | Orientation, intended exploration, meaningful reveal and exit | Visible entry/exit, key content before optional immersion | Scroll lock or motion required to access facts |

No universal page/section order. These examples are reasoning demonstrations only. Evaluate against user jobs, not resemblance to any example.

## 6. Acceptance of the blueprint

All material audience jobs and safety/task constraints are accounted for, required facts have safe evidence treatment, dependencies and disclosure are clear, priority is explicit, omissions have no unacceptable loss, and success is observable. Keep material assumptions and unknowns separate. If a decision is unresolved, state the question, impact, and whether a reversible bounded step is possible. Validate comprehension and task outcomes after implementation; simulated reviews only propose hypotheses.

## Interrupted journeys

For a multi-step or consequential action, identify the entry point, saved state, last confirmed step, next decision and observable end condition. Separate slips such as selecting the adjacent row from mistakes such as misunderstanding the scope of a bulk action. Use clear target feedback or reversible actions for the former and a scope preview or consequence summary for the latter.

Test return from a deep link, refresh or back navigation where applicable. Preserve valid filters and focus. Warn about losing unsaved work when a real loss is possible. After session expiry or changed permissions, re-establish access before restoring any private context. Offer a safe recovery route without exposing another account’s draft. Never assume the product supports persistence, retry or undo.
