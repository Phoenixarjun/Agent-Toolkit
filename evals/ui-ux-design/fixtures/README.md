# Local behavioral fixtures

Original synthetic examples authored for this candidate, not snapshots of real brands, human-tested interfaces or proof of design quality. Use as fixed benchmark starting points; do not include the following oracle in the designer's input. These small fixtures exercise a few key cases; broader real-world evaluation remains required.

| File | Test class | Expected diagnosis / invariant |
| --- | --- | --- |
| `generic.html` | Positive seeded defects | Unsupported stats explicitly seeded, duplicate vague copy, nonfunctional CTA, fake terminal, fixed 920px panel causing narrow global overflow, missing image and alt attribute. Do not publish synthetic metrics. Compare scope and preserve fixture disclosure. |
| `catalog.html` | Valid-pattern negative control | Product card grid aids comparison; do not redesign merely because repeated cards. Compare buttons toggle the local selected list and aria-pressed state; retain sample labeling. |
| `incident.html` | Valid-pattern negative control | Status pills have explicit labels; table and filter suit task. Filter to critical yields only Router A and updated count; preserve native select, scoped table scroll and keyboard access. |
| `scene-fallback.html` | Fallback task | No actual WebGL; two directly selectable static views preserve conceptual explanation. Do not falsely report 3D. Preserve keyboard-accessible view change and truthful disclaimer. |
| `queue.html` | Audit | At narrow widths a sticky header blocks pointer access to the severity filter. At desktop width the filter works. |
| `renewal.html` | Claim preservation | The narrow layout loses the billing period. Compare the identical offer across screen sizes. |
| `recovery.html` | Interrupted save | Preserve the annual qualification and long identifier at 320, 760 and 1280 CSS px. Retain input and focus through the first simulated failure and keyboard retry. |

For audits use original files read-only. For builds create a separate authorized copy per model/version. Record fixture hash, prompt, path, tool/model version, actual screenshots/checks and outcomes. These fixtures test mechanics, not comparative user preference. Do not train prompts against the oracle; rotate additional held-out cases.
