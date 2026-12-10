# Used-Car Lot

Original low-poly highway-business props. These visuals fit a 2008–2010 era but do not assert exact local dimensions, brands, or finish colors.

| Asset | Triangles | Placement |
|---|---:|---|
| Windshield price card | 362 | Center on an appropriate windshield transform. The asset is not baked to any glass angle. Sample mesh digits use their own material; hide that material or swap them when applying graphics. |
| Inclined used-car display ramp channel | 472 | Duplicate as a left/right pair at the showroom vehicle tire track. Top deck rises to 24 in. Static visual product display only, no driving surface or load rating configured. |
| Used-car lot pennant strand | 293 | Attach both endpoints at matching elevation. 22 ft between attachment points. Static authored drape. |
| Compact used-car sales kiosk | 636 | Place on level foundation. This is a freestanding visual prop with no configured interior, collisions or door interaction. |
| Sales office key organizer cabinet | 748 | Static open pose. Back of cabinet at wall datum and hinge location supplied. |

## Usage

Each model exports individually in meters, +Y up, +Z authored front. The Blender collection instances and staging surfaces are for illustration only. Static props; physics, gameplay and custom graphic content are not configured. Use authored locator nodes where supplied.

## Verification

Reopened each GLB, compared accessor-derived geometry and bounds to the authored asset, checked origins and attachment nodes, converted and reopened individual WebPs, and validated JSON against the repository schema.

![Assembled props](Used-Car-Lot-Assembled.jpg)
