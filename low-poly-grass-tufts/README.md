# Low-Poly Grass Tufts

10 grass tufts and clumps built from flat-shaded tapered blades: small, medium and tall tufts, a wide patch, a seed-head clump, a sedge fan, a wildflower tuft, a sprout scatter, a dry tuft and a tall meadow clump.

Each GLB holds one model in meters, with its origin at grade in the centre of the tuft and the blade roots sunk 1 cm, so tufts sit on uneven ground. There is no ground plane and no collider. Every model has two lighter LODs (`-lod1` keeps about 60% of the blades, `-lod2` about a third, as single triangles). `catalog.json` indexes the files and `Low-Poly-Grass-Tufts-all-10.jpg` shows the whole set.

Blade materials are double-sided flat colours named `Grass dark`, `Grass mid`, `Grass light`, `Dry grass dark`, `Dry grass light`, `Seed head`, `Flower white` and `Flower yellow`. Recolour them by material name in three.js, for example to turn a green tuft dry for autumn. Every sidecar is tagged `low-poly` and `claude`.

Built procedurally in Blender through the CLI-Anything Blender harness.
