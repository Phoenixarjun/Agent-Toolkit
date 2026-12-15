# Web 3D engineering details

## Asset pipeline and tooling
Keep source assets immutable and optimize into approved derived paths. Record source hashes/rights, tool versions, settings and outputs. Inspect glTF extension support for installed target; validate with Khronos glTF Validator when available; structural validation cannot prove appearance or licensing. glTF Transform can inspect, simplify, deduplicate and compress meshes/textures; check its installed CLI help rather than assume flags. Compare before/after and reject changes that break labels, normals, silhouette, UVs, animation, transparency or part identity. A local Blender installation/MCP can create or edit approved models; capability-discover, request bounded inputs/outputs and inspect actual export, do not install or connect automatically. Review generated scripts and avoid enabling untrusted embedded code. No external uploads or paid operations by default.

## Rendering implementation
With Three.js, use version-compatible GLTFLoader and optional Draco/KTX2/Meshopt only for the extension present. Configure local decoders as needed; KTX2 hardware format detection precedes texture loading. With React Three Fiber, use its component lifecycle/cache semantics; avoid per-frame React state updates and a second render loop; use imperative transforms inside the supported frame callback. On-demand rendering needs explicit invalidation when external changes occur. A native viewer may provide simpler orbit and loading controls; verify actual keyboard support and fallback instead of assuming it. Reserve canvas size in layout; resize projection and renderer from container dimensions and cap device pixel ratio according to measured quality/performance. PBR color textures and data maps have different color-space semantics; inspect tone mapping/exposure and real material reference. Make explicit which coordinate space camera/target/transforms use. Do not animate DOM state as a proxy for actual domain state.

## Scene contract example (pseudocode, not a ready-to-run API)
```text
p = clamp(motion.currentProgress(regionId), 0, 1)
beat = locateInterval(p, approvedBeatBoundaries)
t = normalize(p, beat.start, beat.end)
pose = sampleCameraAndObjects(beat, easing(t), aspect)
applyPose(pose) # function of p, not delta history
requestRenderIfNeeded()
```
Keep exact boundary states consistent and handle degenerate intervals, resize, restored scroll, jumps, reverse, reduced-motion changes, interruption, user-controlled orbit and route exit. Motion owns event/progress; scene does not alter scroll or trigger business operations. Camera interpolation is not simply interpolating arbitrary Euler angles; use suitable quaternions/orientation interpolation and explicitly handle look-at singularities. Static direct views must preserve the message.

## Lifecycle and measurement
For a single Three.js renderer, track geometry, materials, textures (including image bitmaps where ownership permits), render targets, controls, event subscriptions, decoders/workers, frame callbacks, and asset references. Remove from scene and dispose only owned unshared resources; texture disposal is separate from material disposal. Cancel/ignore late results after unmount. Context loss must not leave essential controls blank. Repeatedly enter/exit and compare resource trends; cached engine resources are not automatically leaks. Keep semantic controls and equivalent text/diagrams outside canvas. Test pointer, keyboard, touch, reduced motion, loading/error and no-GPU fallback. Device/browser, hardware/software renderer, resolution, network and workload must accompany performance observations. Record network bytes including decoder assets, time to meaningful poster/usable view, frame time distributions under interaction, draw calls, geometry, texture estimates and memory trends. Do not claim measured VRAM from estimates or field Web Vitals from one headless run. Prefer a representative hardware test for expensive scenes.

## Optimization order
Measure → identify bottleneck → choose one relevant lever → compare same scene/state/device → retain improvement only if fidelity and interaction survive. Candidate levers: render less often, smaller pixel count, less overdraw/shadows/postprocessing, fewer draw calls/instances, appropriate geometry/LOD, textures/asset loading, cleanup. Budget targets are project-specific, not universal numeric thresholds. If static alternative communicates equally well, return it. No need for a new library or effect merely because it appears in the repertoire.
