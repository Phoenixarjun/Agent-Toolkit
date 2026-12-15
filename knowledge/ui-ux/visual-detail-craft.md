# Visual detail — perception, materials and imagery

Load for material detail decisions. Layout owns semantic spatial order and constraints; Visual Craft owns the visual grammar and token realization. Existing `visual-language.md` and `visual-system.md` define baseline roles.

## First principles
Proximity, alignment and similarity communicate relationships; separation is meaningful only when it maps to a boundary. Contrast and isolation direct attention. Figure/ground matters more than decoration. Establish structure with spacing/weight before outlines/elevation. Use a repeatable rhythm, with distinct internal and between-group gaps; respect touch targets and actual text length. Optical compensation may differ from exact geometry, but keep interaction bounds and focus predictable. Reuse tokens with documented exceptions rather than arbitrary constants.

## Detail patterns
| ID | Treatment | Use and recipe | Reject/check |
| --- | --- | --- | --- |
| VD-01 | Unboxed grouping | Related reading content grouped via spacing/alignment | Missing boundaries for distinct actions |
| VD-02 | Hairline seams | Lists/editorial records separated by quiet lines | Too faint when boundary essential |
| VD-03 | Tonal grouping | Different surface roles for real groups | Color alone for selected/error states |
| VD-04 | True elevation | Temporary/floating layers with purposeful shadow | Everything floating; focus/overlay behavior |
| VD-05 | Offset outline/shadow | Expressive identity with hard-edged depth | Distracting decoration, clipped focus |
| VD-06 | Inset state | Pressed/selected or material cue, explicit labels | Neumorphic ambiguity; verify state contrast |
| VD-07 | Controlled translucency | Overlay showing context with readable backing | Contrast over varied content, blur cost |
| VD-08 | Material grain | Low-amplitude brand texture outside important text | Texture noise, asset size, text contrast |
| VD-09 | Authentic object photography | Proof of form/material, honest crop and scale context | Fabricated or misleading product imagery |
| VD-10 | Annotated screenshot | Real feature/proof with readable callouts and source | Fake UI/numbers; preserve raw evidence link |
| VD-11 | Purpose-built diagram | Relationships and mechanism from source truth | Generic network blobs; accessible explanation |
| VD-12 | Single illustration grammar | Cohesive custom drawings for explanation/brand | Inconsistent stock art; distinguish illustrative |
| VD-13 | Icon system | One consistent stroke/filled convention, labels where needed | Decorative icon per heading; accessible names |
| VD-14 | Quiet chromeless control | Secondary actions still clearly interactive and focusable | Invisible affordance; test hover-free input |
| VD-15 | Brand motif | Repeat one recognizable subject-derived detail selectively | Repetitive motifs overpowering evidence |
| VD-16 | Optical alignment | Adjust apparent alignment of glyphs, icons, numerals in rendered context | Visual movement of hit targets or focus |

## Media and reference protocol
Extract principles from inspiration (relative scale, grouping, material/lighting, rhythm, type roles); do not copy distinctive brand identity, text, artwork, page structure or assets without authorization. Record source, what is adopted and how the result differs. Use available assets with consent and licensing; prefer real proof, clearly label generated/illustrative work, use neutral placeholders only in authorized experiments. Define aspect ratio/crop focal point, alt/description, loading size and static fallback. Use images or custom SVG when they communicate something or express approved character; no automatic icon/asset service or external upload. Test actual rendered hierarchy at full width and narrow view, background contrast, repeated details and missing media.
