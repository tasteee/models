# Low-Poly Grills

Six low-poly grills and smokers for backyards and patios: a charcoal kettle, a three-burner gas grill, an offset smoker, a kamado egg, a flat top griddle and a portable tabletop grill. In this set: Charcoal Kettle Grill (GR-KT), Gas Grill (GR-GS), Offset Smoker (GR-SM), Kamado Egg Grill (GR-KM), Flat Top Griddle (GR-GD), Portable Tabletop Grill (GR-TT). The main models are about 476 to 1,536 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin), with the cooking side and controls toward +Z. Every lid is its own `Lid` node (the smoker also has a `Firebox lid`) with its origin on the back hinge, listed in the sidecar as a revolute `open` joint about X (negative angles lift the front).

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Grills-all-6.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
