# Highway Transitions

Original low-poly residential placement modules. No claim is made about the exact geometry or historical appearance of any individual home.

| Asset | Triangles | Placement |
|---|---:|---|
| Shouldered highway section, 36×96 ft | 20 | Both matched ends span ±18 ft; origin at center. Open seams repeat every 96 ft. Surface at Y=0 in GLB, +Z is travel along straight portions. Cosmetic game art, not traffic-engineering geometry. |
| Highway shoulder taper, 24 to 36 ft | 28 | Origin at 24 ft end and +Z to 36 ft end. Width stays at 24 ft for the first 18 ft, then fans to full width by 96 ft. Reverse with 180° yaw and correct translation. Surface at Y=0 in GLB, +Z is travel along straight portions. Cosmetic game art, not traffic-engineering geometry. |
| Highway right-turn pocket, 120 ft | 54 | Span along +Z 120 ft. Both open end seams are highway 36 ft width. At mid-piece the right pavement reaches +30 ft from center; the left side stays −18 ft. Surface at Y=0 in GLB, +Z is travel along straight portions. Cosmetic game art, not traffic-engineering geometry. |
| Extra asphalt shoulder, 6×48 ft | 8 | Origin at inside edge. Put beside a 24 ft travel lane or separately to lengthen a pull-off. Do not overlay an integrated shoulder. Surface at Y=0 in GLB, +Z is travel along straight portions. Cosmetic game art, not traffic-engineering geometry. |
| Highway approach throat, 36 to 28 ft | 26 | 72 ft along +Z. Origin 36 ft width; upper-width exit 28 ft. Specifically for narrower bridge/town constraints, not a replacement for the primary 24-to-36 taper. Surface at Y=0 in GLB, +Z is travel along straight portions. Cosmetic game art, not traffic-engineering geometry. |

This set connects a 24 ft neighborhood surface to a 36 ft highway with constant 12 ft lane halves and shoulders. Exact paved slab surface Y=0, with lane paint at an imperceptibly raised visual datum. The pocket has a matching 36 ft zone at both ends, the constrained crossing has a 28 ft far seam, and the separate supplemental shoulder must not overlap a connected integrated shoulder. This is reusable game art, not traffic engineering.

## Usage

Each model exports individually in meters, +Y up, +Z authored front. The Blender collection instances and staging surfaces are for illustration only. Static props; physics, gameplay and custom graphic content are not configured. Use authored locator nodes where supplied.

## Verification

Reopened each GLB, compared accessor-derived geometry and bounds to the authored asset, checked origins and attachment nodes, converted and reopened individual WebPs, and validated JSON against the repository schema.

![Assembled props](Highway-Transitions-Assembled.jpg)
