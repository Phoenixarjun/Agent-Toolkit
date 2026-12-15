# Motion patterns — component and navigation transitions

Select only when continuity aids understanding. Use semantic controls, preserve focus and actual route state. These patterns describe behavior, not default animation libraries.

| ID | Pattern | Trigger / intent and behavior | Failure / simpler or accessible alternative | Verify |
| --- | --- | --- | --- | --- |
| MT-01 | Disclosure expand/collapse | User toggles content; optional brief height/opacity | Hidden focusable descendants; native details or instant | Long content, rapid reversal |
| MT-02 | Accordion group | Open related region; independent or exclusive per task | Mandatory single-open loses comparison; direct disclosure | Keyboard and state persistence |
| MT-03 | Tab indicator / panel change | Switch related view; active marker and stable context | Delay or swipe-only access; instant panels | APG keyboard, focus, content |
| MT-04 | Popover emergence | Trigger opens contextual control near anchor | Clipped/hover-only panel; native accessible alternative | Edge placement, escape/focus |
| MT-05 | Modal enter/exit | Explicit interrupt; short overlay transition, focus lifecycle | Background usable while modal; instant modal | Focus containment/restore, close |
| MT-06 | Drawer / sheet | Reveal adjacent task/context; transition follows origin | Full screen takeover on small task; inline panel | Narrow, keyboard, dismissal |
| MT-07 | Toast appearance | Real transient nonblocking notification | Critical info only in toast; persistent inline status | Announcement, timing, focus |
| MT-08 | List insertion/removal | Item actually added/removed; maintain position/context | Animation shifts target under pointer; instant update | Sort/delete/repeated actions |
| MT-09 | Filter result swap | Query/result set changes; preserve controls and loading/error | Crossfade stale data as current; explicit pending | Race/empty/error |
| MT-10 | Sort/reorder continuity | User reorders comparable items; stable item identity | Moving row causes disorientation; simple order change | Correct focus/item identity |
| MT-11 | Shared-element transition | Same item moves from list to detail; continuity across views | Fake shared identity, delayed navigation; cut | Back/forward, route loading |
| MT-12 | Route crossfade | New view, same conceptual context; brief nonblocking transition | Obscures focus or reading; instant navigation | Title, focus, scroll restore |
| MT-13 | Hierarchy push/pop | Drill into/back out of nested view; directional continuity | Direction assumes locale; use plain navigation | Back, RTL, keyboard |
| MT-14 | Layout morph / FLIP | Stable items change geometry; interpolate visual bounds | Wrong order, forced expensive measurement | Resize, interrupt, real layout |
| MT-15 | Staggered group entrance | Related nonessential items arrive together with short bounded delay | Every card animates, long wait; show content immediately | No JS, reduced motion |
| MT-16 | Inline preview swap | Selection updates preview; maintain anchor/context | Missing asset causes blank; static preview fallback | Fast selection, failed image |
