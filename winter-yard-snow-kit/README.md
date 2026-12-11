# Winter Yard Snow Kit

A low-poly winter overlay collection. Original generic assets, not a reconstruction of historical Comanche weather. No extra physics colliders.

Each individual GLB is a real-scale asset. Transform markers are embedded. Blender Z-up +Y corresponds to glTF Y-up −Z.

| Model | Width × height × depth (m) | Triangles |
|---|---|---|
| Patchy Lawn Frost and Snow | 2.461 × 0.118 × 1.524 | 522 |
| Inside Fence Corner Snow Drift | 1.161 × 0.267 × 1.251 | 196 |
| Shoveled Path Edge Pair | 1.372 × 0.155 × 2.438 | 1164 |
| Bootprint Trail on Packed Snow | 0.404 × 0.011 × 3.120 | 714 |

## Placement

- **Patchy Lawn Frost and Snow:** At turf grade, blend loose snow and tufts over existing terrain. Casts no added collider. Straw and grass are original geometry.
- **Inside Fence Corner Snow Drift:** Place origin at the corner of the inside fence faces; Blender quadrant +X +Y (glTF +X -Z). Main heap leaves a 19 mm margin to both fence faces. No extra collision.
- **Shoveled Path Edge Pair:** Connect path-entry to path-exit on 96-in increments along Blender +Y / glTF -Z. Each run preserves a 36-in clear center and fits a 54-in outer width. Use over an existing path. No center mesh or added collision.
- **Bootprint Trail on Packed Snow:** Base surface must be flat. Lifts the compression rims and print floors slightly above grade. Repeat at 3.36 m, or use a single trail. No runtime imprint generation or added collision.

Do not use these prop surfaces as collision. The existing underlying roof/terrain/structure remains authoritative.

![Assembled props](winter-yard-snow-kit-Assembled.jpg)
