# Emergency Vehicles Collection

Police SUV, police sedan, ambulance and fire engine with light bars, liveries and opening-part pivots. The set has 12 models: 4 vehicles in two or three paints each. Each main GLB holds one vehicle in meter units, with +Y up, +Z forward and the origin on the ground under the center of the vehicle. Every model has two lower-detail LODs (`-lod1`, `-lod2`).

| Vehicle | Paints | Length | Height |
| --- | --- | --- | --- |
| Police SUV | Black and White, White, Navy | 5.52 m | 2.33 m |
| Police Sedan | Black and White, White, Navy | 5.63 m | 1.97 m |
| Ambulance | White and Red, White and Orange, Yellow and Green | 6.91 m | 3.05 m |
| Fire Truck | Red, Lime, White | 9.98 m | 3.52 m |

## Parts

Wheels are separate nodes (`wheel-front-l`, `wheel-rear-r` and so on, left meaning the driver side at +X) with their origin on the hub, so they can spin and steer. Moving parts such as a ladder, dump bed, tow boom, stop arm or pop-top roof are separate nodes with their origin on the hinge. Each sidecar lists these nodes under `parts` with their pivot positions. No animations, joint limits or physics values are included.

Body paint uses the `paint` material and the second livery color uses `paint2`, so both can be recolored.

## Files

Per model: `<slug>.glb`, `<slug>-lod1.glb`, `<slug>-lod2.glb`, `<slug>.webp` and `<slug>.metadata.json` (full asset-kit record, schema v1). `catalog.json` indexes the files for the viewer. `Emergency-Vehicles-all-12.jpg` shows every model and `Emergency-Vehicles-True-Scale.jpg` shows one of each vehicle beside a 1.75 m person.

## Validation

Every package passes the asset kit `validate.py` (taxonomy v2 adds the `emergency`, `suvs` and `vans` subcategories) and every sidecar passes `docs/published-asset.schema.json`. Dimensions, bounds and triangle counts are measured from the exported GLBs. Collision is a box from those bounds, not a tuned collider.

Built procedurally in Blender through the CLI-Anything Blender harness.
