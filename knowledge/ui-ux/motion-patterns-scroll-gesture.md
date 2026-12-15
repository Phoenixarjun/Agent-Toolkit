# Motion patterns — scroll and direct manipulation

Preserve ordinary scrolling and essential content. Choose discrete vs progress-linked explicitly. Do not implement every section as a pinned story. See motion-engineering for state/fallback requirements.

| ID | Pattern | Trigger / intent and behavior | Failure / simpler or accessible alternative | Verify |
| --- | --- | --- | --- | --- |
| MS-01 | Once-only viewport reveal | Enter threshold; optional reveal of nonessential material | Content invisible before JS; default visible | Reload midpage, reduce |
| MS-02 | Scroll-linked progress | Actual reading/section progress maps to indicator | Misleading total or stale state; simple position | Backscroll, resize, restore |
| MS-03 | Sticky context | Preserve useful reference while related content passes | Header covers focus, pin too long; inline reference | Narrow and keyboard |
| MS-04 | Discrete chapter switch | Explicit controls or section thresholds select real state | Scroll-only steps inaccessible; direct navigation | Jump/reverse/URL anchor |
| MS-05 | Scrubbed sequence | Scroll progress deterministically maps between scene states | Accumulated delta drift; static steps | Fast jump, reverse, refresh |
| MS-06 | Scroll-linked mask | Reveal layer/illustration to explain part of subject | Hides evidence; always visible alternative | Crop, reflow, reduction |
| MS-07 | Depth parallax | Local layers shift to communicate intentional depth | Vestibular discomfort or cost; static layers | Reduced motion, low device |
| MS-08 | Horizontal narrative | Content benefits from horizontal spatial relation, optional native scroll | Trapped vertical scroll; vertical equivalent | Keyboard, touch, narrow |
| MS-09 | Scroll snap gallery | Discrete items align naturally in native scroll | Mandatory snapping blocks content; optional snap | Keyboard, free scroll |
| MS-10 | Section focus succession | Active region changes label/highlight or media | Competing moving regions; simple static hierarchy | Reverse, direct links |
| MS-11 | Drag reorder | Direct manipulation follows pointer, commit on valid release | Drag-only task; accessible move buttons | Cancel/keyboard/order |
| MS-12 | Swipe dismissal | Reversible gesture with explicit close alternative | Accidental destructive commit; confirm where needed | Touch cancel, pointer/keyboard |
| MS-13 | Pan/zoom workspace | Inspect canvas/diagram with bounded controls | Traps scrolling, no accessible alternative | Reset, keyboard, text equivalent |
| MS-14 | Scrubbable comparison | Drag/keyboard slider compares same subject at shared scale | Hidden labels or unverifiable before/after | Endpoints, keyboard, source truth |
| MS-15 | Gesture snap-back | Invalid/canceled manipulation returns to actual state | Spring overshoot masks truth; instant reset | Interrupted drag and cancel |
| MS-16 | Scroll restoration transition | Return from detail preserves prior anchor/state | Smooth scroll resets user position | Back/forward, async content |
