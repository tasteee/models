# Low-Poly Tents

Five low-poly tents and shelters for campsites: a dome tent, a canvas A-frame tent, a family cabin tent, a glamping bell tent and a tarp lean-to. In this set: Dome Tent (TE-DM), A-Frame Tent (TE-AF), Cabin Tent (TE-CB), Canvas Bell Tent (TE-BL), Tarp Shelter (TE-TP). The main models are about 312 to 838 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). Doors face +Z. The tent body, rain fly, door, poles and guy lines are separate nodes, so a game can hide the fly or the lines.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Tents-all-5.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
