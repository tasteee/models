# Low-Poly Cars

Low-poly cars. So far one model, the Classic Fastback: a 1960s-style fastback sports car with a long hood, hood scoop, round headlamps in a wide grille, side scoops and three-bar tail lamps, in red, dark green and white. It is generic, with no badges or logos. The main models are about 2,008 triangles.

It was built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) as a trial against the Blender pipeline used for the [cars](../cars/) set, then finished in Blender. The cabin, with its set-in windshield, side windows and rear glass, is built in Blender, and the car follows the same vehicle conventions:

- Meter units, Y up, +Z forward, ground-center origin, real-world size (4.7 m long).
- Nodes `body`, `cabin`, `details` and four wheels (`wheel-front-l` and so on) under one root. Each wheel's origin sits at its hub, and the sidecar lists the pivots.
- Body paint is the `paint` material, so it can be recoloured at runtime. Every mesh has one atlas UV set by facing direction, and `<slug>-mask.png` marks the painted areas (red channel). See `extensions.paint_prep` in each sidecar.
- Three lower-detail LODs (`-lod1`, `-lod2`, `-lod3`). LOD3 merges the static parts into one `body` node for far distances.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview, tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Cars-all-3.jpg) or [catalog](catalog.json).
