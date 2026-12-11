# Low-Poly Troughs and Feeders

Five low-poly troughs and feeders: a galvanized stock tank, a wooden water trough, a V feed trough, a covered hay rack feeder and a round bale feeder ring. In this set: Galvanized Stock Tank (TR-ST), Wooden Water Trough (TR-WT), V Feed Trough (TR-VF), Hay Rack Feeder (TR-HR), Round Bale Feeder (TR-BF). The main models are about 120 to 1,356 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). Water and feed are their own flat materials, so the game can hide or recolor them.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Troughs-and-Feeders-all-5.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
