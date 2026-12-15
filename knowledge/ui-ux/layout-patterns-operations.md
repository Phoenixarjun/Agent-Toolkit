# Operational and Application Layout Patterns

Load for performing tasks, monitoring, configuring, editing or comparing objects. Stability, scannability, state visibility and recovery often outweigh novelty. Do not import marketing style defaults into high-frequency tools.

| ID / pattern | Best fit / geometry | Avoid when / alternatives | Responsive / motion boundary |
| --- | --- | --- | --- |
| O01 App Shell | Frequent workflows need stable navigation, main region and utilities | One small task; navigation chrome dominates | Adapt nav to accessible compact form; preserve route/current context and actions |
| O02 Master–Detail | Choose an entity then inspect/edit it with list context | All entities must be simultaneously compared | Narrow layout uses a clear detail route/pane and back/restore selection; avoid focus loss |
| O03 Workspace + Inspector | Editing a document/object with contextual tools/properties | Simple read-only content; unnecessary split | Prioritize workspace; accessible toggled inspector with preserved state; no overlay obscuring focus |
| O04 Dashboard Modules | Monitor distinct metrics/states with meaningful priority and links | Generic decorative KPIs or every metric equally weighted | Urgency and core actions survive reflow; preserve semantic labels, compare stable scales |
| O05 Uniform Object Grid | Browse comparable visual objects/products/items; consistent anatomy | Different evidence weights or precise multi-attribute comparison | Flexible columns; stable per-item anatomy, clear links/actions and image size |
| O06 Filtered Results | Search/filter a collection with visible criteria and result context | Tiny list or primary narrative | Filters may collapse behind explicit accessible controls; show active criteria and result state |
| O07 Data Table | Scan structured rows/columns, compare, sort/filter precise values | Long narrative or purely visual browsing | Preserve associations and headers; local horizontal scroll when necessary; row details if appropriate, not lossy cardification |
| O08 Form Flow | Complete a transaction/configuration; related fields and validation | Artificial stepper for few simple inputs | Natural field order, error growth, touch and keyboard; preserve entered data and back navigation |
| O09 Split Review + Action | Review cost/changes/context alongside consequential action | Simple reversible task or summary hidden until after commit | Stack review before action; keep cost/impact/required confirmation visible; avoid obscuring errors |
| O10 Board | Items grouped by workflow state with possible movement | Tasks require precise tabular comparison or drag is sole access | Narrow column/list switch; accessible non-drag state transition; preserve group labels/order |
| O11 Hierarchical Navigator | Browse nested structures or related objects with depth | Flat list or hierarchy not meaningful | Compact drill-down/breadcrumb alternative; preserve location and keyboard navigation |
| O12 Map/Canvas Workspace | Spatial topology or objects require interactive area and context/tools | Static explanation sufficient, expensive canvas without purpose | Local pan/zoom only where essential; semantic equivalent/list, explicit controls and alternate access; keep tools/focus reachable |
| O13 Review and Resume | A multi-step task can be interrupted or re-entered | One quick field, or retaining sensitive input is prohibited | Show current step, saved state and safe return point. Restore only authorized values. Revalidate stale data before commit. |
| O14 Batch Results | A bulk action can partially succeed | A genuinely atomic action | Keep per-item outcome, reason and next action. Separate unknown from failed. Retry only eligible items and preserve successful outcomes on mobile. |

## Critical operational constraints

Reserve space for real loading/error/empty and degraded states. Design for frequent interaction without unnecessary animations or moving controls. Repetition is often useful, especially for forms, comparable items and predictable navigation. Avoid concealing warnings, filters, recovery or decisions for superficial minimalism. Persistent controls must not obscure focus or meaningful content on small screens. Use the accessibility and interaction references for actual behavior; this file does not replace them.
