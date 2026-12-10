# Driveways & Walkways

Original low-poly residential placement modules. No claim is made about the exact geometry or historical appearance of any individual home.

| Asset | Triangles | Placement |
|---|---:|---|
| Paired concrete driveway wheel strips | 40 | Snap front/rear center locators at identical grade; connect the front to the twin-track apron’s track-out node. Each strip is 26 in wide; no concrete fills grass gap. |
| Twin-track driveway apron transition | 52 | Use alongside existing street-driveway-apron-12ft, not as a duplicate. Snap top at its walk_out centered 6 in above road datum; matching rear endpoints on the wheel strips. Both models share road-base elevation. |
| Flush utility-cut sidewalk bay, 8 ft | 28 | Same 96×60 in footprint, +6 in top and grade corner as street-sidewalk-straight-8ft. This is specifically a flush utility trench geometry insert, not a duplicate of the existing cracked/patched material variant. |
| Oblong flagstone stepping stone | 44 | Grade center; repeat with varied yaw or alternate with the rounded paver. |
| Round cast-concrete stepping paver | 92 | Grade center. Decorative, no embedded physics setup. |

The preview reuses the existing Street-to-Door 12 ft curb apron and standard sidewalk, neither added again to the catalog. The twin-track apron is the new yard-side fork that bridges that existing full-width apron to two 26 in wheel strips. The repaired bay is a flush utility insert matching the existing sidewalk snap and top, not another copy of the previous patched texture preset.

## Usage

Each model exports individually in meters, +Y up, +Z authored front. The Blender collection instances and staging surfaces are for illustration only. Static props; physics, gameplay and custom graphic content are not configured. Use authored locator nodes where supplied.

## Verification

Reopened each GLB, compared accessor-derived geometry and bounds to the authored asset, checked origins and attachment nodes, converted and reopened individual WebPs, and validated JSON against the repository schema.

![Assembled props](Driveway-and-Walkways-Assembled.jpg)
