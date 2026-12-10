# Football Field & Track

Original low-poly sports route props. These visuals fit a 2008–2010 era but do not assert exact local dimensions, brands, or finish colors.

| Asset | Triangles | Placement |
|---|---:|---|
| Single-stem football goalpost | 228 | Place crossbar center on field datum, depth offset sleeve is 65 in behind it. Decorative period-compatible post; not a survey or regulation claim. |
| Football goalpost protective wrap | 524 | Use at goalpost ground-sleeve node. Hollow collar; the exposed concrete sleeve enters from below. |
| Numbered soft yard marker | 264 | Ground center. Geometry number is baked; author a separate material or replace overlays for other yard lines. |
| Portable sideline down indicator | 156 | Place along sideline. Replaceable score front anchor included; demo digit is static. |
| Freestanding track hurdle | 260 | Origin at midpoint on track; top rail marks face +Z. |
| Adjustable track starting blocks | 288 | Center on track at ready line; this is a static two-pedal prop. |
| Track start lane box | 132 | Place to either side of a staging lane; number 4 is baked visual geometry. |

## Usage

Each model exports individually in meters, +Y up, +Z authored front. The Blender collection instances and staging surfaces are for illustration only. Static poses and score digits only; physics, gameplay and custom score content are not configured. Use authored locator nodes where supplied.

## Verification

Reopened each GLB, compared accessor-derived geometry and bounds to the authored asset, checked origins and attachment nodes, converted and reopened individual WebPs, and validated JSON against the repository schema.

![Assembled props](Football-Field-and-Track-Assembled.jpg)
