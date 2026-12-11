# Interior Walls & Junctions

Static low-poly architectural modules. The kit uses **proposed** dimensions, not claims about the current game's `house-interior-door.v1`.

| Asset | Triangles | Placement |
|---|---:|---|
| 12-inch straight interior partition | 12 | Start centered on the wall plane; +X advances, +Y up, +Z Finish A. |
| 24-inch straight interior partition | 12 | Start centered on the wall plane; +X advances, +Y up, +Z Finish A. |
| 48-inch straight interior partition | 12 | Start centered on the wall plane; +X advances, +Y up, +Z Finish A. |
| 4-inch interior corner junction | 12 | Place on the centerline intersection, then butt adjacent segments to each named face at ±2 in. |
| 4-inch interior tee junction | 12 | Place on the centerline intersection, then butt adjacent segments to each named face at ±2 in. |
| 48-inch partition with 34 × 82 in doorway | 28 | Place at floor-centered span start. Jamb and casing start at opening-bottom-left. Opening heads at 82 in. |
| 72-inch partition with 60 × 82 in doorway | 28 | Place at floor-centered span start. Jamb and casing start at opening-bottom-left. Opening heads at 82 in. |

![Assembly overview](Interior-Partitions-Assembled.jpg)

## Installation

GLB coordinates are in meters, +Y up, +Z faces finish A. Authoring inch values in metadata are multiplied by exactly 0.0254 for world placement.

Walls are 4 inches thick and 96 inches high. Swap either `FinishA` (+Z) or `FinishB` (−Z) without changing the other side. Ends/top/bottom use `WallCore`; the opening reveal has its own slot. Junctions are one centralized 4×4 inch patch (X,Z = ±2), and arms begin **at the patch faces**, not the centerline. The L opens along +X and +Z; the T connects −X, +X and +Z. Snapping the arm start two inches away from center ensures no overlapping interior slab volumes. L face X=−2 matches the +Z-running exterior finish A; face Z=−2 uses finish B. The inactive core faces are capped and touch corresponding wall end caps.

The 48 in host provides a true 34×82 in single opening from X=7 to X=41 in; the 72 in host provides a true 60×82 in double opening from X=6 to X=66 in. Both start at floor Y=0. Use [matching jambs, casing and leaves](../floor-plan-interior-doorways-kit/README.md). For collisions use left/right boxes and a header box, not a collision slab spanning the opening.

The Blender file contains an assembled preview and a separate edit scene for each reusable part.
