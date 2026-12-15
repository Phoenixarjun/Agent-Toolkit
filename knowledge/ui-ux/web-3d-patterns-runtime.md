# Runtime, interaction and performance patterns

Each row is a technical decision aid; confirm implementation against installed tools and actual asset/scene evidence.

| ID / pattern | Use when | Avoid / risk | Apply | Verify |
| --- | --- | --- | --- | --- |
| 3R-01 Progress-to-pose mapping | Scroll-linked scene | Scroll must not be trapped | Map current clamped progress to state; one owner | Jump/reverse/refresh/resize |
| 3R-02 Discrete beat controller | User-paced storyboard | Mandatory long animation blocks comprehension | Select beat directly and allow skip/reset | Keyboard, deep link, interrupted transition |
| 3R-03 Input arbitration | Orbit and page scroll coexist | Gesture steals vertical navigation | Define focus/active region and touch policy | Test mouse, touch, keyboard |
| 3R-04 Poster-first loading | Heavy nonessential scene | Poster misrepresents product | Reserve aspect, load on intent/visibility | Inspect failure, layout stability and action access |
| 3R-05 Lazy asset fetch | Below-fold or optional view | Critical media delayed unnecessarily | Preload only material resources, cancel stale work | Measure actual load and race behavior |
| 3R-06 On-demand render | Scene usually static | Continuous simulation/controls require updates | Invalidate on actual change, pause idle | Check no frozen transitions or wasted frames |
| 3R-07 Instancing | Many repeated mesh/material instances | Each object needs incompatible material/topology | Use instance attributes and stable IDs | Measure draw calls and picking fidelity |
| 3R-08 Shared resource ownership | Repeated assets/materials across objects | Shared disposal would break another view | Reference ownership or explicit lifetime | Repeated mount/unmount, no stale resource use |
| 3R-09 Adaptive render quality | Variable GPU budget | Rapid quality oscillation | Use bounded pixel ratio/effects tiers with hysteresis | Observe frame times and clarity |
| 3R-10 Viewport/aspect adaptation | Responsive scene container | Camera framing clipped on narrow layouts | Observe container resize, adjust projection and safe area | Inspect narrow/wide and orientation change |
| 3R-11 Context loss recovery | GPU resource loss | Infinite retry or blank primary task | Show static fallback, bounded recover or disable scene | Exercise simulated loss and recovery where supported |
| 3R-12 Reduced-motion scene | Motion sensitive or prefers reduced motion | Required content only reachable through motion | Use static key views/direct controls | Test reduced preference and task equivalence |
| 3R-13 Offscreen suspension | Scene not visible or tab hidden | Required state updates accidentally paused | Pause rendering not domain state; resume current pose | Check hide/show and scroll restoration |
| 3R-14 Lifecycle cleanup | SPA navigation and reinitialization | Disposal of still-shared assets | Cancel loaders/callbacks, remove listeners, dispose owned resources | Cycle mount/unmount; inspect trends |
