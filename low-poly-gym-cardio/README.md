# Low-Poly Gym Cardio

Four low-poly cardio machines: a treadmill, an upright exercise bike, an elliptical trainer and an air rowing machine. In this set: Treadmill (CA-TM), Exercise Bike (CA-EB), Elliptical Trainer (CA-EL), Rowing Machine (CA-RW). The main models are about 588 to 988 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the floor (floor-center origin). The user faces -Z: consoles and screens are toward -Z (the back of the model is +Z). The bike pedal crank is its own node on the bottom bracket with a revolute joint about X; the rower seat is its own node with a prismatic joint along Z.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Gym-Cardio-all-4.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
