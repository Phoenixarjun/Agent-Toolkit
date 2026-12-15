# Motion patterns — microinteractions and feedback

Choose from actual action/state and user need. All essential feedback works without animation; actual business state wins. Timing comes from the shared motion grammar, not hard-coded recipes.

| ID | Pattern | Trigger / intent and behavior | Failure / simpler or accessible alternative | Verify |
| --- | --- | --- | --- | --- |
| MI-01 | Press acknowledgment | Pointer/keyboard activation; subtle pressed state, immediate response | Scale causes layout shift; use color/border | Repeat, focus, touch |
| MI-02 | Hover affordance | Pointer presence indicates interaction, not hidden facts | Hover-only behavior; persistent label/focus | Keyboard and touch |
| MI-03 | Focus transition | Focus moves; visible outline/state, no delayed indication | Animated outline hides focus; instant focus | Keyboard and sticky bounds |
| MI-04 | Toggle state | Explicit change of boolean; thumb/label tracks actual state | False optimistic success; rollback and text | Fast toggle, reduced motion |
| MI-05 | Selection marker | Select option; active indicator maps to real value | Moving underline only; semantic selected state | Arrow keys and state sync |
| MI-06 | Copy confirmation | Clipboard promise resolves; brief text/icon feedback | Claims copied before result; failure message | Denied clipboard, repeat |
| MI-07 | Inline validation | Appropriate input/submit event; precise error/hint near field | Shaking/continuous errors; stable text | Focus, correction, screen reader |
| MI-08 | Pending action | Request begins; preserve label/context, prevent unsafe duplicates | Indefinite spinner only; status, cancel if possible | Slow/fail, repeat |
| MI-09 | Determinate progress | Real measurable work advances; display truthful percent | Fake smooth percentage; indeterminate if unknown | Stalled, complete, error |
| MI-10 | Indeterminate progress | Unknown duration; clear activity status | Implies completion time; static status/reduced motion | Timeout/retry |
| MI-11 | Skeleton placeholder | Known eventual geometry during fetch | Invented content or long shimmer; static reserved area | Layout shift, reduced motion |
| MI-12 | Success state | Confirmed operation; inline status/action availability | Celebratory blocking overlay; quiet text | Actual confirmation and focus |
| MI-13 | Error recovery | Failure; explain and expose retry/correct | Red flash or dismissing useful error | Retry, text/contrast |
| MI-14 | Undo affordance | Reversible confirmed action; timed or persistent undo | Inaccessible expiring control; reasonable access | Undo, timeout, focus |
| MI-15 | Optimistic reconciliation | Local tentative update; pending marker then commit/rollback | Stale response wins; state IDs/reconcile | Race, rollback |
| MI-16 | Count/state change | Real quantity changes; stable-width numeric update | Animated fake metric; instant value | Screen reader, exact final value |
| MI-17 | Busy-to-ready | Resource becomes available; enable actual control | Motion promises unavailable state | Network/failure and disabled semantics |
| MI-18 | Reveal validation summary | Form submit fails; summary and focus to useful error | Smooth scroll traps; jump to summary | Keyboard, text, multiple errors |
