# Low-Poly Christmas String Lights

Twelve low-poly light strings: C9 runs (multicolor, warm, swag, corner, gable), mini, fairy, icicle, net, G40 globe and rope lights, plus a bistro post set. In this set: C9 Multicolor String Lights (XL-C9), C9 Warm White String Lights (XL-CW), C9 Swag String Lights (XL-CS), C9 Corner String Lights (XL-CC), Gable Roofline Lights (XL-RL), Mini Multicolor String Lights (XL-MS), Fairy Light Swags (XL-FS), Icicle Lights (XL-IC), Net Lights (XL-NT), G40 Globe String Lights (XL-GB), Rope Light (XL-RP), Bistro Light Posts (XL-BP). The main models are about 152 to 2,736 triangles, in the same low-poly style as the other low-poly sets. Tagged `christmas`, `low-poly` and `claude`.

Light runs use a run-start origin: the run starts at the origin and follows +X, with the mounting line at Y=0 (drops and swags hang below it). Most are 3 m long. The bistro post set is floor-center. Bulbs sit in a `Bulbs` node with one glowing material per color (`Bulbs red · <name>`), so a game can swap or dim colors by material name.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly`, `claude` and `christmas`.

See the [rendered lineup](Low-Poly-Christmas-String-Lights-all-12.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
