# Low-Poly Hay Bales

Five low-poly hay pieces: a round bale, a wrapped round bale, a square bale, a stack of square bales and a pyramid of round bales. In this set: Round Hay Bale (HB-RD), Wrapped Round Bale (HB-WR), Square Hay Bale (HB-SQ), Square Bale Stack (HB-SS), Round Bale Stack (HB-RS). The main models are about 68 to 3,040 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). Round bales lie on their side.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Hay-Bales-all-5.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
