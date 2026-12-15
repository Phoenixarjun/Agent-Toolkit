# Visual styles — material and atmosphere

Surface/material treatments can be local rather than a global theme. Use with a structural base. Never infer performance or accessibility from a treatment name.

| ID | Pattern | Mechanics / fit | Reject or adapt when | Verify / alternative |
| --- | --- | --- | --- | --- |
| VS-27 | Glassmorphism | Translucency and selective blur reveal layering/context; stable readable backing | Busy backgrounds, low contrast, heavy blur or indistinguishable layers | Test every background/state and device; solid overlay fallback |
| VS-28 | Frosted panel | Local matte translucent panel with consistent opacity and boundary | No meaningful layer, expensive backdrop | Test text and forced colors; opaque tonal surface |
| VS-29 | Neumorphism / soft UI | Subtle same-hue emboss/inset for a material motif | Interactive states indistinct or contrast weak | Explicit label/border/focus; avoid as sole control affordance |
| VS-30 | Skeuomorphism | Familiar object/material metaphor aids interpretation | Decorative replicas obscure function or nonliteral expectations | Verify recognizable action; plain labeled control |
| VS-31 | Clay / soft 3D | Rounded sculptural illustrative assets with soft light | Forms replace product truth or assets dominate | Honest illustration label and lightweight fallback |
| VS-32 | Metallic / industrial | Controlled specular and graphite/silver material cues | Glossy chrome competes with text or implies physical product quality | Use real material proof; matte neutral base |
| VS-33 | Organic minimalism | Warm paper, natural forms, low-chroma palette and authentic images | Warm muted text lacks contrast or forces lifestyle identity | Check reading/controls; neutral editorial |
| VS-34 | Wabi-sabi-inspired | Restrained texture and intentionally irregular material details | Cultural caricature or illegible irregularity | Use grounded brand reasons; minimalism |
| VS-35 | Tactile paper | Light grain, printing-like edges, ink hierarchy | Texture harms contrast or download weight | Test actual samples; flat paper tone |
| VS-36 | Cinematic dark | Controlled highlights, dark scene, restrained overlay around real media | Every surface black, controls hard to find, GPU excess | Static readable proof and clear action; local scene only |
| VS-37 | Gradient field | Intentional depth/color transition as backdrop or motif | Gradient used as default technology signal or obscures text | Sample contrast across field; plain color if no value |
| VS-38 | Duotone / halftone graphic | Cohesive two-tone illustration/portrait treatment; editorial expression | Recolored evidence changes meaningful facts | Preserve original; use explicitly illustrative material |
| VS-39 | Flat vector | Clear silhouette and controlled shapes; scalable diagrams/illustration | Generic icon-circle repetition | Subject-specific diagram, labels/alt; typography-only |
| VS-40 | Photographic realism | Authenticated real images lead visual language, quiet supporting UI | Missing provenance, misleading crop/scale or synthetic proof | Honest caption, responsive crop; diagram if more informative |
