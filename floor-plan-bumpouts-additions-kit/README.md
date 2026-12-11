# Bump-outs & Additions Kit

Original low-poly models for a generic residential building kit. Neither props nor measurements represent verified historical Comanche fixtures.

| Model | Surface | Width × height × depth (m) | Tris |
|---|---|---|---|
| Angled Bay Window Glazed Insert | wall | 1.981 × 1.219 × 0.636 | 324 |
| Angled Bay Window Exterior Shell | wall | 2.045 × 1.607 × 0.502 | 80 |
| Square-Corner Bump-out Room Shell | floor | 1.829 × 2.438 × 1.219 | 128 |
| Bump-out Single Six-Inch Slab | floor | 1.829 × 0.152 × 1.219 | 196 |
| Bump-out Entry Return Covers | floor | 1.702 × 2.438 × 0.010 | 40 |

Individual GLBs use meters, +Y up and +Z outward, with exported snap markers. The editable Blender collections are Z-up. Key fits use the ¼ inch grid. Core fit geometry is authoritative; accents, radii and bevels may use half-ticks. Generic reusable profiles, not as-built historic measurements or building-code guidance.

## Fit notes

- Bay insert and shell share the 78 × 48 in rough-opening datum. Line up rough-opening-origin: bay sticks out +Z and its main face is 18 in out; in-wall returns span Z=−6 to 0 in. Glazing is an alpha-enabled assigned material, not an opaque infill.
- Bump-out shell and floor share house-floor-join at the house opening plane. Outside footprint 72 × 48 in, 60 in clear rear passage, 96 in wall height, 36 × 48 in front window hole at a 36 in sill. Front window opening is unfilled and can take an independent insert.
- The finished top of the single slab is Y=0, where the wall shell starts. The whole visible slab is exactly 6 in thick; the painted underside is a material only.
- Return covers attach on both sides of the rear opening. Additional roof, structure and collision are separate integration work; there is deliberately no straight default roof or closed rear wall in this shell.

Checked GLB v2 containers, bounds, nonzero triangle area, material alpha, metadata and thumbnail decoding.

![Assembled props](Bump-Outs-Small-Additions-Assembled.jpg)
