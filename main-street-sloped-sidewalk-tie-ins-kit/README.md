# Sloped Sidewalk Tie-ins

Original low-poly residential placement modules. No claim is made about the exact geometry or historical appearance of any individual home.

| Asset | Triangles | Placement |
|---|---:|---|
| Main Street sidewalk ramp, 6 in over 6 ft | 12 | Local low façade seam (0,0,0). Ascends along +X exactly 6 in over 72 in, extends outward +Z depth 72 in. Constant 6 in vertical slab depth. |
| Flush storefront sidewalk pad, 72 × 72 in | 12 | Top at local Y=0; full 72×72 in dry-laid visual span. Body below grade. |
| Flush storefront short infill, 48 × 72 in | 12 | 4 ft run fits shorter storefronts. Same 6 ft sidewalk depth and flush checked edges. |
| Flush sidewalk depth tie, 6 ft to 5 ft | 12 | Top local Y=0, 48 in run +X; depth 72 in at x=0 and 60 in at x=48. Align narrower end to the original sidewalk finished top, not original road datum. |
| Flush exterior threshold saddle, 44 in | 16 | 44 in wide, 22 in depth, extends 3 in below flush top. Place in a reserved gap, not on top of an existing slab. |

The ramp ascends along the façade rather than across the curb like the Street-to-Door curb ramp. Finished LOW façade-side corner is local (0,0,0) m. HIGH face is (1.8288, .1524, 0) m. Depth is +Z up to 1.8288 m. The 48 in taper gives a flush 6 ft-to-5 ft depth transition, not another curb ramp. A separate shallow threshold may be recessed at an opening. No compliance or gameplay-controller claim.

## Usage

Each model exports individually in meters, +Y up, +Z authored front. The Blender collection instances and staging surfaces are for illustration only. Static props; physics, gameplay and custom graphic content are not configured. Use authored locator nodes where supplied.

## Verification

Reopened each GLB, compared accessor-derived geometry and bounds to the authored asset, checked origins and attachment nodes, converted and reopened individual WebPs, and validated JSON against the repository schema.

![Assembled props](Sloped-Sidewalk-Tie-Ins-Assembled.jpg)
