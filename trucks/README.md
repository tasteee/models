# Trucks Collection

Five pickups (compact, heavy-duty crew cab, full-size crew cab, dually and regular cab long bed), a lifted 4x4, box truck, semi cab, dump truck and tow truck, plus an angular electric truck, a classic step-side pickup and a rusted farm truck. The set has 39 models: 13 vehicles in two or three paints each. Each main GLB holds one vehicle in meter units, with +Y up, +Z forward and the origin on the ground under the center of the vehicle. Every model has three lower-detail LODs: `-lod1` keeps about 60% of the triangles, `-lod2` about 30%, and `-lod3` is a far-distance version of 2,000 to 4,000 triangles. In `-lod3` the static parts are merged into one `body` node (one draw per material), tiny details are dropped, and wheels and moving parts keep their own nodes and pivots. Paint materials and UVs are kept, so the mask recolors it like the full model. All GLBs go through a glTF-Transform pass before publishing: identical meshes are shared (matching wheels use one mesh), and UVs are stored as 16-bit values. Positions and normals stay full floats, so wheel and part pivots are exact. The files are plain glTF 2.0 with no required extensions, so three.js, model-viewer and Blender load them with no decoder.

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
| Angular Electric Truck | Brushed Steel, Black, White | 5.79 m | 1.92 m |
| Classic Step-Side Pickup | Teal and White, Red, Black | 5.40 m | 1.98 m |
| Rusted Farm Truck | Faded Blue, Faded Red, Faded Green | 6.38 m | 2.36 m |

## Parts

Wheels are separate nodes (`wheel-front-l`, `wheel-rear-r` and so on, left meaning the driver side at +X) with their origin on the hub, so they can spin and steer. Moving parts such as a ladder, dump bed, tow boom, stop arm or pop-top roof are separate nodes with their origin on the hinge. Each sidecar lists these nodes under `parts` with their pivot positions. No animations, joint limits or physics values are included.

## Repainting in the game

Body paint is always the material named `paint`, and the second color (roof, stripes, two-tone panels) is `paint2` on two-tone vehicles (the sidecar says `second_paint_material: null` when there is none). Trim, chrome, glass, lights, tires and rims are on their own materials, so a repaint never touches them.

```ts
let myPaint = null
carScene.traverse((node) => {
  const isPaint = node.isMesh && node.material.name === 'paint'
  if (!isPaint) return
  myPaint ??= node.material.clone()
  node.material = myPaint
})
myPaint.color.set('#c0392b')
myPaint.map = flamesTexture
myPaint.needsUpdate = true
```

The glTF loader puts the material name on the material, not the mesh, so look it up through `mesh.material.name`. Clone it once per vehicle so one repaint does not change every copy. Do the same with `paint2` for the second color.

**UVs:** every mesh has one UV map with the same arrangement on every vehicle: the left side, right side, top and bottom in one column, then the front and back beside them, all at one texel scale within the vehicle. A stripe or flame drawn along the left-side band follows the body from nose to tail. Wheels sit in their own corner. Each sidecar lists the exact UV rectangle of every side under `extensions.paint_prep.regions_uv` (glTF texture space, origin at the top left).

**Mask:** `<slug>-mask.png` (1024 px) marks what is visible from outside: red is `paint`, green is `paint2`, blue is decals and livery, black is everything else. Use it to keep a pattern on the paint and off the trim. Set `texture.flipY = false` when you load it, like any glTF texture.

The `paint` material keeps the solid color of the paint variant, so the models still look right with no texture.

## Files

Per model: `<slug>.glb`, `<slug>-lod1.glb`, `<slug>-lod2.glb`, `<slug>-lod3.glb`, `<slug>.webp`, `<slug>-mask.png` and `<slug>.metadata.json` (full asset-kit record, schema v1). `catalog.json` indexes the files for the viewer. `Trucks-all-39.jpg` shows every model and `Trucks-True-Scale.jpg` shows one of each vehicle beside a 1.75 m person.

## Validation

Every package passes the asset kit `validate.py` (taxonomy v2 adds the `emergency`, `suvs`, `vans`, `motorcycles` and `carts` subcategories) and every sidecar passes `docs/published-asset.schema.json`. Dimensions, bounds and triangle counts are measured from the exported GLBs. Collision is a box from those bounds, not a tuned collider.

Built procedurally in Blender through the CLI-Anything Blender harness.
