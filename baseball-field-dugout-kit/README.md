# Baseball Field & Dugout

Original low-poly sports props. These visuals fit a 2008–2010 era but do not assert exact local dimensions, brands, or finish colors.

| Asset | Triangles | Placement |
|---|---:|---|
| Quilted infield base | 198 | Ground center; use at first, second or third base. 15-inch period-style visual size; no field layout prescribed. |
| Pentagonal home plate | 32 | Ground center in the plate working datum; bury the lower dark edge as desired. |
| Pitching rubber | 56 | Ground center; use at mound surface elevation. |
| Period ballfield scoreboard | 357 | Ground center. Demo digits are baked geometry; display-center is provided for a future dynamic screen. |
| Angled chain-link backstop bay | 768 | Join-left and join-right at an 8 ft repeat. Paired adjacent posts at the splice do not overlap. Overhang points toward authored front (+Z). Existing ordinary chain-link fence asset is not required. |
| Three-tier aluminum field bleachers | 972 | Ground at frame skids; spectator front is +Z. Built as a static prop. |
| Painted-frame dugout bench | 252 | Ground center. Designed to stage against a dugout wall, independent of the bleachers. |

## Usage

Each model exports individually in meters, +Y up, +Z authored front. The Blender collection instances and staging surfaces are for illustration only. Static poses and score digits only; physics, gameplay and custom score content are not configured. Use authored locator nodes where supplied.

## Verification

Reopened each GLB, compared accessor-derived geometry and bounds to the authored asset, checked origins and attachment nodes, converted and reopened individual WebPs, and validated JSON against the repository schema.

![Assembled props](Baseball-Field-and-Dugout-Assembled.jpg)
