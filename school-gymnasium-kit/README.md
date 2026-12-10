# School Gym

Original low-poly sports props. These visuals fit a 2008–2010 era but do not assert exact local dimensions, brands, or finish colors.

| Asset | Triangles | Placement |
|---|---:|---|
| Wall-mounted folding basketball goal | 928 | Static extended pose. Wall origin at rim height, nominally 10 ft above finished floor; two folding hinge locators included. No operating mechanism. |
| Retractable gym bleacher bank | 1004 | Floor origin at rear. Two bank attachment points for repeated bays; railing included on each independent bank. Static extended pose. |
| Gym wall safety pad module | 80 | Front faces +Z; wall base center origin, place each segment on a 24 in pitch. |
| School volleyball net and padded uprights | 1144 | Post sockets on floor at both ends; centered floor datum. This is a narrow sideline prop. Nominal installed demo top band is 8 ft. |
| Gym scorekeeper table | 324 | Floor center. Removable-looking court-side equipment; scoreboard not included. |
| Tabletop scorer flip display | 210 | Set on the scorer table or any flat surface. Demo digits are baked geometry. |

## Usage

Each model exports individually in meters, +Y up, +Z authored front. The Blender collection instances and staging surfaces are for illustration only. Static poses and score digits only; physics, gameplay and custom score content are not configured. Use authored locator nodes where supplied.

## Verification

Reopened each GLB, compared accessor-derived geometry and bounds to the authored asset, checked origins and attachment nodes, converted and reopened individual WebPs, and validated JSON against the repository schema.

![Assembled props](School-Gym-Assembled.jpg)
