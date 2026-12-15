# Web 3D reasoning — choose the smallest truthful spatial experience

## Decision method
Start from the task: inspect a physical product, understand topology/relationships, visualize measured geometry, explore a spatial environment or express an approved aesthetic. Identify what is lost in still/diagram/video and whether the loss affects the user's objective. An aesthetic-only choice may be valid for an expressive experience but must not compete with required information/actions. Do not make the canvas the sole source of required content. Check touch/keyboard equivalent, reduced-motion and no-GPU experience.

| Need | First candidate | Escalate when |
| --- | --- | --- |
| Show static shape/material | Real photographs or still render | User needs selectable angles or hidden spatial relations |
| Explain known process | Annotated SVG/DOM or video with controls | Continuous geometry/interaction changes understanding |
| Inspect one model | Existing lightweight viewer (e.g. model-viewer if supported) | Need custom camera choreography, scenes or interaction |
| Custom scene | Existing Three.js/R3F or equivalent | Measured requirements justify additional effects |
| Massive spatial data | Specialized streaming/rendering engine | Ordinary scene cannot meet verified scale |

Treat technologies as options, not defaults. Validate installed APIs and target version. A general UI profile need not install 3D dependencies. Local licensed assets and deterministic geometry beat generative assets when precision matters. Procedural geometry may accurately communicate abstract relationships; label conceptual illustrations. Never imply a demo is a real internal product view.

## Optimize against cost, not slogans
Track network transfer vs decoded data separately. A compressed GLB can still consume large GPU memory; decode/transcode time can offset transfer savings. Estimate an uncompressed RGBA8 texture as width × height × 4 bytes; a complete mip chain adds roughly one third before padding, duplication, other maps, multisampling and render targets. This is an estimate, not a GPU reading. At 60 fps nominal frame interval is about 16.7 ms; it is not a guarantee or a universal performance gate. GPU work and CPU frame work may overlap. Measure bottleneck under representative interactions and device profiles. Reduce expensive effect cost, pixel ratio, shadows or overdraw when fill-rate limited; reduce submission/material switches or instance repeated geometry when CPU/draw-call limited; resize/compress textures and dispose resources when memory limited. Avoid indiscriminate simplification of small critical features.

## Decision sequence
1. Establish actual task and assets → 2. compare media → 3. choose smallest runtime → 4. define camera/scene/input contract → 5. define fallback and device budgets → 6. build a vertical slice → 7. measure bottlenecks and optimize one variable → 8. verify fidelity, access and lifecycle. Never convert a creative storyboard into a claim of real rendering.

Examples: a network topology is often clearer as a 2D graph; choose 3D only if depth encodes real relations. An appliance viewer may benefit from orbit and zoom; avoid autoplay and preserve dimensions/specification in HTML. A cinematic campaign may use baked video with a static alternate if interaction adds little; do not hide purchase actions. A technical exploded diagram must correspond to real asset structure, not guessed geometry. A dashboard with hundreds of moving objects often needs static summaries and on-demand rendering, not decorative 3D.
