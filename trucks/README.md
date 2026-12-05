# Trucks Collection

Five pickups (compact, heavy-duty crew cab, full-size crew cab, dually and regular cab long bed), plus a lifted 4x4, box truck, semi cab, dump truck and tow truck. The set has 30 models: 10 vehicles in two or three paints each. Each main GLB holds one vehicle in meter units, with +Y up, +Z forward and the origin on the ground under the center of the vehicle. Every model has two lower-detail LODs (`-lod1`, `-lod2`).

| Vehicle | Paints | Length | Height |
| --- | --- | --- | --- |
| Pickup Truck | Red, White, Blue | 5.91 m | 2.34 m |
| Heavy-Duty Crew Cab Pickup | Black, White, Red | 6.50 m | 2.48 m |
| Full-Size Crew Cab Pickup | Silver, Blue, Cream | 6.29 m | 2.39 m |
| Dually Work Truck | White, Silver, Navy | 7.08 m | 2.46 m |
| Regular Cab Long Bed Pickup | White, Red and White, Green and White | 6.45 m | 2.38 m |
| Lifted 4x4 Pickup | Green, Orange, Black | 6.05 m | 2.64 m |
| Box Truck | White, Red, Navy | 9.30 m | 3.67 m |
| Semi Truck Cab | Red, Blue, White | 9.00 m | 4.21 m |
| Dump Truck | Yellow, Orange, Red | 9.45 m | 3.76 m |
| Tow Truck | Red, White, Yellow | 8.97 m | 3.14 m |

## Parts

Wheels are separate nodes (`wheel-front-l`, `wheel-rear-r` and so on, left meaning the driver side at +X) with their origin on the hub, so they can spin and steer. Moving parts such as a ladder, dump bed, tow boom, stop arm or pop-top roof are separate nodes with their origin on the hinge. Each sidecar lists these nodes under `parts` with their pivot positions. No animations, joint limits or physics values are included.

Body paint uses the `paint` material and the second livery color uses `paint2`, so both can be recolored.

## Files

Per model: `<slug>.glb`, `<slug>-lod1.glb`, `<slug>-lod2.glb`, `<slug>.webp` and `<slug>.metadata.json` (full asset-kit record, schema v1). `catalog.json` indexes the files for the viewer. `Trucks-all-30.jpg` shows every model and `Trucks-True-Scale.jpg` shows one of each vehicle beside a 1.75 m person.

## Validation

Every package passes the asset kit `validate.py` (taxonomy v2 adds the `emergency`, `suvs` and `vans` subcategories) and every sidecar passes `docs/published-asset.schema.json`. Dimensions, bounds and triangle counts are measured from the exported GLBs. Collision is a box from those bounds, not a tuned collider.

Built procedurally in Blender through the CLI-Anything Blender harness.
