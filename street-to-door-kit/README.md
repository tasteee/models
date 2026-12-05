# Street-to-Door Kit

Twelve stackable-in-plan pieces for the space between a road and a front door. Includes separate collision GLBs, construction anchors, and two test layouts. Editable Blender sources are available separately. **Do not stack floor finishes or add a second collider under the same walk surface.**

![Street-to-Door Kit](Street-to-Door-Kit.jpg)

## Pick the pieces

| Set | Pieces |
| --- | --- |
| Sidewalk | 8 ft straight, 4 ft infill, 5 ft 90° corner. Main sidewalk strip is 5 ft deep. |
| Curb | 8 ft straight, 4 ft infill, outside 90° return. Straight curb is 6 in wide. |
| Road approaches | 8 ft curb ramp with flares and a tactile strip; 12 ft driveway apron. The central walking lane rises 6 in over 72 in. |
| Building approaches | 4 × 8 ft front walk, three-rise front steps, 4 × 4 ft house landing, 8 × 5 ft storefront landing. |

[House approach](Street-to-Door-House.jpg) · [Storefront approach](Street-to-Door-Storefront.jpg)

## Snap and place

- Use **¼-inch integer ticks** as in the Comanche building kit. One tick is 0.00635 m. Store authored transforms in building-local X/Y/Z-up and convert once at import: GLB coordinates are (x,y,z) = authored (X,Z,-Y), in meters. Allowed local yaw turns are 0°, 90°, 180°, 270°. Do not resize these preset modules without regenerating their collision.
- For the street pieces, place at the **road datum**. Road top is 0, curb/sidewalk top is +6 in. A curb lives outside the sidewalk footprint. The curb ramp and driveway apron replace **both sidewalk and curb** within their span; don't put straight curb mesh through the ramp.
- Snap side edges by named ports and edge width, slope, and orientation. For a corner pointing +Y, connect `sidewalk_out` to the next straight sidewalk’s `sidewalk_left`, then rotate that sidewalk +90° around authored Z. Do the same with the outside curb return. Use the sidecars’ integer `anchors_ticks`, not bounding-box edges.
- Walks, steps, and landings have a **local lower finished datum**. Place them at the adjoining walking height, not blindly at road grade. For the house fixture the walk starts at +6 in, and the steps rise 18 in to a porch and flush door at +24 in. The storefront landing is set at +6 in, flush with the sidewalk.
- Pick **clean**, **cracked**, or **patched** from `KHR_materials_variants`; clean is the ordinary GLB fallback. These are material-only finishes, not duplicated geometry. The three concrete JPEGs are also supplied. Default UV scale is one repeat per 4 ft. Preserve material slot names and the independent tactile material.

## Collision and verification

For each piece load its `*-collision.glb` as a static trimesh with exactly the same world transform. Do not auto-generate a box collider around a slope or stair visual. Parts meet at grade. Expansion joints, embossed tactile details and the visual step treads don't interrupt the walking surface. Steps use a simple ramp between the exact finish elevations; foot-plant animation, if added later, should sample the visible treads separately.

The supplied [layout fixtures](layout-fixtures.json) and [Rapier walk test](verify-walks.mjs) run **six routes** with a 45 cm-diameter capsule: through the house opening and back, across the driveway, through the storefront opening and back, and around the 90° corner. The store route is continuous without a stair step. These are game dimensions and proof layouts, not surveyed Comanche details or construction/accessibility certification. This repo release doesn't install the kit into the game.

Reproduce the collision check inside this folder:

```sh
npm install --no-save @dimforge/rapier3d-compat@0.17.3
node verify-walks.mjs
```
