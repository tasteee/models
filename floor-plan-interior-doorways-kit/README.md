# Interior Doorways

Static low-poly architectural modules. The kit uses **proposed** dimensions, not claims about the current game's `house-interior-door.v1`.

| Asset | Triangles | Placement |
|---|---:|---|
| 34 × 82 in interior door jamb | 56 | At host opening-bottom-left. Lower jambs touch Y=0; depth centered from Z=−2 to +2 inches. |
| 34 × 82 in interior door casing | 56 | Front at +Z. Reuse on rear with +Y yaw 180° and translate by nominal opening width in X. Two casing pieces not included. |
| 60 × 82 in interior door jamb | 56 | At host opening-bottom-left. Lower jambs touch Y=0; depth centered from Z=−2 to +2 inches. |
| 60 × 82 in interior door casing | 56 | Front at +Z. Reuse on rear with +Y yaw 180° and translate by nominal opening width in X. Two casing pieces not included. |
| Single hinged panel leaf | 604 | Rotate the placed model about its root axis instead of baking the panel into the jamb. This GLB includes no animation or colliders. |
| Double Left hinged panel leaf | 604 | Rotate the placed model about its root axis instead of baking the panel into the jamb. This GLB includes no animation or colliders. |
| Double Right hinged panel leaf | 604 | Rotate the placed model about its root axis instead of baking the panel into the jamb. This GLB includes no animation or colliders. |

![Assembly overview](Interior-Doorways-Assembled.jpg)

## Installation

GLB coordinates are in meters, +Y up, +Z faces finish A. Authoring inch values in metadata are multiplied by exactly 0.0254 for world placement.

The reusable single and double frames fit [matching wall hosts](../floor-plan-interior-partitions-kit/README.md), with nominal rough opening 34×82 in or 60×82 in and host depth 4 in. Place jamb and casing at the host opening-bottom-left. Both jambs are sill-free. The finished frame clear widths are 32.50 in and 58.50 in before leaves; corresponding single and paired leaves are 32 and 28.96 in wide. The casing fronts are individual; for the rear, turn another casing 180° around +Y and shift by the full rough width on X.

The left and right leaves have their own hinge-root, and their resting panel spans from Z=−1.375 to 0 in relative to that root. Install the single axis at (0.96, 0.60, 0.6875) in and double axes at (0.90, 0.60, 0.6875) and (59.10, 0.60, 0.6875) in, all relative to the jamb. Rotate left-hand leaves by −90° or right-hand leaves by +90° about +Y for a fully open visual pose away from the jamb stop (toward +Z). Keep collars, casing and frame static; animate the separate leaf and sync a runtime collision box to its root if needed. GLBs contain no runtime interactions or colliders.

The Blender file contains an assembled preview and a separate edit scene for each reusable part.
