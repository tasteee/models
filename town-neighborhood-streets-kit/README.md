# Neighborhood Streets

Original low-poly residential placement modules. No claim is made about the exact geometry or historical appearance of any individual home.

| Asset | Triangles | Placement |
|---|---:|---|
| Neighborhood street, 24×48 ft | 14 | 24 ft width ±12 about centerline; open edges at both yawsafe ends; repeat every 48 ft. Surface at Y=0 in GLB, +Z is travel along straight portions. Cosmetic game art, not traffic-engineering geometry. |
| Neighborhood street 90° bend | 147 | Start ±12ft at origin; turns right to a +X tangent at (36,0,36) ft. Outlet spans Z24–48 ft at X36 ft. Use 90° yaw at straight seam. Surface at Y=0 in GLB, +Z is travel along straight portions. Cosmetic game art, not traffic-engineering geometry. |
| Neighborhood 24 ft T-junction | 26 | Stem start (0,0,0); outlets (-24,0,24) and (+24,0,24) ft. Three 24 ft seams; no far leg. Surface at Y=0 in GLB, +Z is travel along straight portions. Cosmetic game art, not traffic-engineering geometry. |
| Neighborhood paved dead-end bulb | 121 | Begin at origin, faced +Z. Bulb center is 48 ft from start; outer radius is 28 ft. No curb or fence included. |
| Neighborhood 24 ft four-way crossing | 42 | Origin on south through leg, north outlet (0,0,48), side outlets (±24,0,24) ft. Surface at Y=0 in GLB, +Z is travel along straight portions. Cosmetic game art, not traffic-engineering geometry. |

The 24 ft traveled surface is uncollided decorative art at local Y=0. Place named center seams without adding shoulders or curbs unless desired. The assembled JPEG checks straight → T-junction → turned 90° bend → onward straight, with true uncovered exits. Curved segment uses a 36 ft centerline radius; build-system exact seams are at the ends, not on the faceted arc.

## Usage

Each model exports individually in meters, +Y up, +Z authored front. The Blender collection instances and staging surfaces are for illustration only. Static props; physics, gameplay and custom graphic content are not configured. Use authored locator nodes where supplied.

## Verification

Reopened each GLB, compared accessor-derived geometry and bounds to the authored asset, checked origins and attachment nodes, converted and reopened individual WebPs, and validated JSON against the repository schema.

![Assembled props](Neighborhood-Streets-Assembled.jpg)
