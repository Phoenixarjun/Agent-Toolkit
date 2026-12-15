# Scene and rendering patterns

Each row is a technical decision aid; confirm implementation against installed tools and actual asset/scene evidence.

| ID / pattern | Use when | Avoid / risk | Apply | Verify |
| --- | --- | --- | --- | --- |
| 3S-01 Single object viewer | Inspect one model | Custom narrative not required | Prefer existing simple viewer, optional orbit | Keyboard equivalent, framing and load failure |
| 3S-02 Orthographic inspection | Compare dimensions without perspective emphasis | Need realistic perspective context | Choose scale and near/far from model bounds | Check measure/labels and resize |
| 3S-03 Perspective composition | Depth and spatial relationships | Distortion compromises evaluation | Fit FOV, pose, distance and target to subject | Check framing across aspects |
| 3S-04 Orbit around stable target | User needs selectable angles | Autoplay disorients or obscures content | Clamp orbit/zoom, give reset and direct controls | Verify touch/keyboard and exit |
| 3S-05 Camera keyframes | Storyboard-defined views | Incremental camera drift | Interpolate position/target or quaternion with stable endpoints | Jump/reverse and compare keyframes |
| 3S-06 Curve path | Continuous spatial travel | Path clips through geometry | Sample path by distance where relevant, explicit orientation | Inspect intermediate poses and continuity |
| 3S-07 Exploded assembly | Real component relationships | Invented internals or misleading separation | Use verified part IDs and initial transforms | Inspect assembly restoration and proof |
| 3S-08 Cutaway/clipping | Expose meaningful internal region | Cuts hide or distort unsupported structure | Bound clipping plane and provide labels | Test completeness and restore |
| 3S-09 PBR material roles | Represent known physical material | Speculative appearance treated as evidence | Separate base color, roughness, metalness, normals and environment | Inspect reference under lighting |
| 3S-10 Unlit technical material | Color encodes category/state | Realistic shading required | Preserve semantic color and legibility | Check contrast and alternative labels |
| 3S-11 Environment lighting | Material reflection and ambience | HDR assets too heavy or misleading color | Choose restrained environment and tone mapping | Inspect exposure, asset budget and fidelity |
| 3S-12 Key/fill/rim setup | Art-directed subject readability | Excess lights create unnecessary cost | Choose only needed lights and shadow casters | Inspect shadow/detail and GPU cost |
| 3S-13 Selective shadows | Depth cues at contact points | Tiny costly dynamic shadows | Limit map size/casters; consider baked contact shadows | Test motion and device tier |
| 3S-14 Limited postprocessing | Specific depth/color/edge effect | Full-screen effects obscure facts or exceed budget | Disable per-tier with legible base scene | Measure frame cost and final pixels |
