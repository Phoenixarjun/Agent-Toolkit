# Asset and modeling patterns

Each row is a technical decision aid; confirm implementation against installed tools and actual asset/scene evidence.

| ID / pattern | Use when | Avoid / risk | Apply | Verify |
| --- | --- | --- | --- | --- |
| 3A-01 Procedural primitives | Simple abstract/known geometry | No guessed product anatomy | Set units, pivots and bounded segment counts | Verify bounds and meaning |
| 3A-02 Licensed model reuse | Existing accurate geometry | Unclear rights or provenance | Inventory license/source and asset version | Inspect rights and render fidelity |
| 3A-03 Source to glTF/GLB | Interoperable delivery | Unsupported extensions or lost animation | Export copy, retain source and validator report | Check scale, nodes, material and clips |
| 3A-04 Topology cleanup | Duplicate/unused data or export defects | Do not alter meaningful joints | Remove unused resources, repair normals deliberately | Compare silhouette and poses |
| 3A-05 Mesh simplification | Geometry bottleneck | Thin edges, deforming or small critical details | Use error tolerance and compare source | Inspect close-ups and animations |
| 3A-06 Meshopt compression | Geometry/animation transfer pressure | Decoder unavailable or decode dominates | Confirm extension/decoder support | Measure bytes and decode time |
| 3A-07 Draco compression | Large static mesh transfer | Decode cost or unsupported target | Configure correct decoder, compare alternative | Measure transfer, decode and fidelity |
| 3A-08 Texture resize | Oversized source maps | Legible labels or macro detail would vanish | Use projected texel need per map | Inspect distant and close views |
| 3A-09 KTX2/Basis | GPU texture memory/transfer pressure | Unsupported transcoder or critical artifacts | Select ETC1S/UASTC by map and fidelity; check renderer support | Compare artifacts, actual load and memory |
| 3A-10 Atlas or material consolidation | Many small compatible surfaces | Different UV behavior or filtering bleed | Keep semantic/material boundaries and padding | Compare draw calls and seams |
| 3A-11 Baked lighting | Static scene with costly lights | Dynamic objects need accurate changing illumination | Bake appropriate maps without double lighting | Inspect dynamic/static consistency |
| 3A-12 Level of detail | Large models at varied screen sizes | LOD changes obscure important information | Choose by projected size, hysteresis and feature fidelity | Test transitions and close inspection |
| 3A-13 Asset variants | Low-end and high-end device differences | Different variants misrepresent actual product | Shared semantic structure and approved reduced asset | Compare parity and fallback |
| 3A-14 Animation integrity | Rigged or morphing model | Compression may change timing or pose | Retain bindings, clips, sampling and bounds | Test first/last/intermediate frames |
