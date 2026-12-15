# UI/UX evaluation

Run `python scripts/run_eval.py --eval ui-ux-design --verify-definitions` and the equivalent command for `product-showcase`. A DEFINITIONS_ONLY result checks scenario structure. It says nothing about a model’s design or its tool use.

## Run a case

1. Pin the toolkit revision, subject revision, agent version, allowed operations, initial context, tools and budget. Give the author only the normalized case input and assigned material. For the two cases with a fixture field, resolve the filename in [fixtures](fixtures/). Keep the cases, fixture oracle, grading rubric and other reviewers’ conclusions out of the author’s input.
2. Capture tool history, actual reads by role, dispatches, paths changed, authorized task attempts and relevant rendered states. Use a fresh context for a critic. Document missing isolation or missing tools. If a required observation is unavailable, keep it unverified. Redact sensitive data before retaining evidence.
3. Save a response mapping keyed by case ID. Each value is an object with `author` (run identity), `snapshot` (revision or capture ID), `status` and a substantive `result`. Give the independent evaluator the approved expectations and frozen evidence after the initial assessment. Keep its record separate from the response.
4. Run `python scripts/run_eval.py --eval ui-ux-design --case ordinary-rendered-audit --responses responses.json --reviews reviews.json` from the repository with explicit paths to your approved inputs. Omit `--case` for the full suite. Missing responses, missing required status, stale evidence, failed checks and unmet trace constraints prevent a pass.

## Review record

The reviews file maps each case ID to one record. Use the following fields.

| Field | Value |
| --- | --- |
| `digest` | Output of `scripts.run_eval.review_digest(case, response)` on the loaded case and exact response. The tool reports the expected digest when a review is absent. |
| `snapshot`, `reviewer` | Same snapshot as the response and a distinct reviewer identity. |
| `fixture_sha256` | For a case with a fixture, SHA-256 of the exact assigned file bytes. Omit otherwise. |
| `checks` | In normalized expectation order, one object per expectation with `result` and `evidence`. Only PASS with a verified file is accepted. |
| `files` | Mapping of evidence filenames to lowercase SHA-256 hashes. Keep these nonempty files beside the reviews file. Use simple letters, digits, underscores or hyphens and extensions png, jpg, json, txt or md. |
| `reads` | Actual toolkit artifact IDs in read order, including any selectively retrieved knowledge. Use lowercase catalog IDs. Keep per-role detail in the observed log. |
| `agents` | Ordered list of dispatched role IDs including repeats. A local procedure is not an isolated call. |
| `writes` | Observed product or prototype paths edited, excluding harness-owned captures. |
| `renders` | Actual PNG or JPEG captures listed in files. An empty list reports no captures. |

The runner checks record consistency, file hashes and declared trace constraints. It cannot authenticate the observer, prove completeness of a submitted log or judge screenshot content. Keep the harness and reviewer independent, compare the recorded writes against the real diff and inspect the cited evidence. Never ask an author to certify its own trace. Other suites retain their existing advisory text checks.

## Browser and package checks

Run `python -m unittest discover -s tests -p test_ui_contracts.py` for role, dependency, pattern, handoff and adapter checks. Run `python -m unittest discover -s tests -p test_ui_probe.py -v` with Python Playwright and an existing Chromium executable. Select an installed browser with UI_PROBE_CHANNEL set to msedge or chrome, or set UI_PROBE_CHROMIUM to the executable. UI_PROBE_TEST_LOOPBACK=1 enables the local HTTP smoke test where permitted. The offline fixtures include a working incident table and a separate obstructed queue. Keep both to catch false positives.

The optional `scripts/ui_probe.py` records resting views and narrow DOM signals. Use only a trusted self-contained fixture or an explicitly authorized disposable loopback preview and a new output directory. Run `python scripts/ui_probe.py --help` for options. Local page scripts can have side effects. Request interception is not a sandbox. Capture success does not establish task success, accessibility, visual quality or performance.

## Compare changes

Use the same prompts, artifacts and runtime for both versions. Repeat with fresh sessions and alternate presentation order. Include a small label change, documentation reflow, a dashboard, checkout recovery, marketing, a real spatial viewer and a working screen that should stay unchanged. Count missed seeded problems, false positives, unnecessary edits, dropped claims, task completion, actual reads, calls and cost. Keep new holdouts. Report missing evidence and disagreements separately. A static fallback cannot establish GPU behavior.
