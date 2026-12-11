# Low-Poly Gym Strength

Eight low-poly strength pieces: a flat bench, a bench press, a squat rack, a dumbbell rack, a single dumbbell, three kettlebells, a loaded barbell and a weight plate tree. In this set: Flat Weight Bench (ST-FB), Bench Press (ST-BP), Squat Rack (ST-SR), Dumbbell Rack (ST-DR), Hex Dumbbell (ST-DB), Kettlebells (ST-KB), Loaded Barbell (ST-BB), Weight Plate Tree (ST-PT). The main models are about 120 to 2,620 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the floor (floor-center origin). Barbells are their own node, so the game can lift one off its rack.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Gym-Strength-all-8.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
