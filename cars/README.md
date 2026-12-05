# Cars Collection

Hatchback, family sedan, sports coupe, muscle car, taxi and station wagon. The set has 18 models: 6 vehicles in two or three paints each. Each main GLB holds one vehicle in meter units, with +Y up, +Z forward and the origin on the ground under the center of the vehicle. Every model has two lower-detail LODs (`-lod1`, `-lod2`).

| Vehicle | Paints | Length | Height |
| --- | --- | --- | --- |
| Compact Hatchback | Sky Blue, Yellow, White | 4.35 m | 1.60 m |
| Family Sedan | Silver, Blue, Red | 5.09 m | 1.47 m |
| Sports Coupe | Red, Yellow, Black | 4.78 m | 1.24 m |
| Muscle Car | Orange, Blue, Black | 5.22 m | 1.33 m |
| Taxi | Yellow, Green, White | 5.09 m | 1.72 m |
| Station Wagon | Woodie, Red, Green | 5.13 m | 1.58 m |

## Parts

Wheels are separate nodes (`wheel-front-l`, `wheel-rear-r` and so on, left meaning the driver side at +X) with their origin on the hub, so they can spin and steer. Moving parts such as a ladder, dump bed, tow boom, stop arm or pop-top roof are separate nodes with their origin on the hinge. Each sidecar lists these nodes under `parts` with their pivot positions. No animations, joint limits or physics values are included.

Body paint uses the `paint` material and the second livery color uses `paint2`, so both can be recolored.

## Files

Per model: `<slug>.glb`, `<slug>-lod1.glb`, `<slug>-lod2.glb`, `<slug>.webp` and `<slug>.metadata.json` (full asset-kit record, schema v1). `catalog.json` indexes the files for the viewer. `Cars-all-18.jpg` shows every model and `Cars-True-Scale.jpg` shows one of each vehicle beside a 1.75 m person.

## Validation

Every package passes the asset kit `validate.py` (taxonomy v2 adds the `emergency`, `suvs` and `vans` subcategories) and every sidecar passes `docs/published-asset.schema.json`. Dimensions, bounds and triangle counts are measured from the exported GLBs. Collision is a box from those bounds, not a tuned collider.

Built procedurally in Blender through the CLI-Anything Blender harness.
