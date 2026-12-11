# Low-Poly Gym Gear

Six low-poly gym pieces: a yoga mat with blocks, a punching bag on a stand, a pull-up station, medicine balls, a plyo box and a stability ball. In this set: Yoga Mat (GG-YM), Punching Bag on a Stand (GG-PB), Pull-Up Station (GG-PU), Medicine Balls (GG-MB), Plyo Box (GG-PX), Stability Ball (GG-SB). The main models are about 88 to 1,692 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the floor (floor-center origin). The punching bag is its own node with the origin on the hook; the sidecar lists two revolute joints (about X and Z) so it can swing.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Gym-Gear-all-6.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
