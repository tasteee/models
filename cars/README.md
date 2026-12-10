# Cars Collection

Hatchbacks, sedans, coupes, sports cars, wagons, luxury cars and classics: compact hatchback, hot hatch, mini hatch, family and compact sedans, sports coupe, mid-engine wedge, long-nose sports car, pony car, muscle car, taxi, station wagon, sport wagon, luxury sedan, grand tourer, convertible roadster, bubble beetle, tailfin cruiser, wood panel wagon, boxy 80s sedan, pop-up headlight sports car and lowrider. The set has 66 models: 22 vehicles in two or three paints each. Each main GLB holds one vehicle in meter units, with +Y up, +Z forward and the origin on the ground under the center of the vehicle. Every model has three lower-detail LODs: `-lod1` keeps about 60% of the triangles, `-lod2` about 30%, and `-lod3` is a far-distance version of 2,000 to 4,000 triangles. In `-lod3` the static parts are merged into one `body` node (one draw per material), tiny details are dropped, and wheels and moving parts keep their own nodes and pivots. Paint materials and UVs are kept, so the mask recolors it like the full model. All GLBs go through a glTF-Transform pass before publishing: identical meshes are shared (matching wheels use one mesh), and UVs are stored as 16-bit values. Positions and normals stay full floats, so wheel and part pivots are exact. The files are plain glTF 2.0 with no required extensions, so three.js, model-viewer and Blender load them with no decoder.

| Vehicle | Paints | Length | Height |
| --- | --- | --- | --- |
| Compact Hatchback | Sky Blue, Yellow, White | 4.35 m | 1.60 m |
| Family Sedan | Silver, Blue, Red | 5.09 m | 1.47 m |
| Sports Coupe | Red, Yellow, Black | 4.78 m | 1.24 m |
| Muscle Car | Orange, Blue, Black | 5.22 m | 1.33 m |
| Taxi | Yellow, Green, White | 5.09 m | 1.72 m |
| Station Wagon | Woodie, Red, Green | 5.13 m | 1.58 m |
| Mid-Engine Wedge | Red, White, Gray | 4.33 m | 1.18 m |
| Long-Nose Sports Car | Silver, Orange, Blue | 4.93 m | 1.22 m |
| Pony Car | Red, Blue with White Stripes, Gray | 5.00 m | 1.33 m |
| Hot Hatch | White, Blue, Black | 4.66 m | 1.41 m |
| Mini Hatch | Red and White, Green and White, Sky Blue and Black | 4.09 m | 1.42 m |
| Compact Sedan | Silver, Teal, White | 4.88 m | 1.42 m |
| Sport Wagon | Navy, Silver, Green | 5.10 m | 1.46 m |
| Luxury Sedan | Black, Silver, Champagne | 5.45 m | 1.50 m |
| Grand Tourer Coupe | Green, Silver, Burgundy | 5.08 m | 1.38 m |
| Convertible Roadster | Red, Silver, Green | 4.24 m | 1.17 m |
| Bubble Beetle Car | Sky Blue, Yellow, Red | 4.29 m | 1.48 m |
| Tailfin Cruiser | Pink and White, Mint and White, Red and White | 6.19 m | 1.40 m |
| Wood Panel Wagon | Cream, Green, Brown | 5.89 m | 1.57 m |
| Boxy 80s Sedan | Blue, Cream, Burgundy | 5.08 m | 1.65 m |
| Pop-Up Headlight Sports Car | Red, White, Black | 4.55 m | 1.20 m |
| Lowrider | Purple, Red, Teal | 6.01 m | 1.32 m |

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

Per model: `<slug>.glb`, `<slug>-lod1.glb`, `<slug>-lod2.glb`, `<slug>-lod3.glb`, `<slug>.webp`, `<slug>-mask.png` and `<slug>.metadata.json` (full asset-kit record, schema v1). `catalog.json` indexes the files for the viewer. `Cars-all-66.jpg` shows every model and `Cars-True-Scale.jpg` shows one of each vehicle beside a 1.75 m person.

## Validation

Every package passes the asset kit `validate.py` (taxonomy v2 adds the `emergency`, `suvs`, `vans`, `motorcycles` and `carts` subcategories) and every sidecar passes `docs/published-asset.schema.json`. Dimensions, bounds and triangle counts are measured from the exported GLBs. Collision is a box from those bounds, not a tuned collider.

Built procedurally in Blender through the CLI-Anything Blender harness.
