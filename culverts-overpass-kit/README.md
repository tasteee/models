# Culverts & Overpass Details

Seven original, low-poly game assets for a creek-to-overpass connection. These are generic period-compatible visual props, not a reconstruction of a specific site and not civil engineering designs. The Blender file contains editable individual pieces and an assembled demonstration; background terrain, water, and deck slabs in the preview are not separate exports.

| Piece | Registration |
| --- | --- |
| Open ribbed culvert mouth | At the common `headwall-face` datum; +Z points creekward. The sleeve extends 72 in behind the headwall and projects 6 in in front. Its ends and internal bore are open. |
| Round-bore concrete headwall | Shares `headwall-face` and the pipe's 29 in bore-center height. The wall's aperture is actual geometry, not a dark disc. |
| Tapered culvert wingwall | Attach the same prop to the wingwall anchors on either side of the headwall, facing +Z for both. |
| Stepped overpass abutment bay | `join-left` is at origin; `join-right` is exactly +144 in (+3.6576 m) on X. The `bearing-seat-datum` is on the flat upper shelf. |
| Laminated steel bridge bearing pad | `seat-bottom` mates with `bearing-seat-datum`; `deck-soffit` is +8.15 in (+0.2070 m) above it. |
| Two-beam bridge rail repeat bay | Place end to end on X using `join-left` and `join-right`, 120 in (3.048 m) apart. Both posts are inside each bay so snapped repeats don't double posts. |
| Two-beam bridge rail terminal | Attach its `join-left` to the open repeat-bay splice, yaw 0° at right end or 180° at left. The nose is a solid cap. |

Exports use meters, +Y up and +Z front, with visible pivots available as named GLB nodes. Colliders, water, road coverage, and gameplay behavior are not baked in.

![Assembled culvert and overpass props](Culverts-and-Overpass-Assembled.jpg)
