# Low-Poly Planters

Eight low-poly planters and garden pots: small and large terracotta pots, a cedar raised box, a stone trough, a tall modern cylinder, a half barrel, a concrete bowl and a window box. In this set: Small Terracotta Pot (PL-TS), Large Terracotta Pot (PL-TL), Cedar Raised Planter Box (PL-CB), Stone Trough Planter (PL-TR), Tall Modern Cylinder Planter (PL-CY), Half Barrel Planter (PL-HB), Concrete Bowl Planter (PL-BW), Window Box Planter (PL-WB). The main models are about 192 to 892 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). The soil is its own `Soil` node just below the rim, and the `plant` attachment point sits on top of the soil in the middle, so a plant model can be dropped in.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Planters-all-8.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
