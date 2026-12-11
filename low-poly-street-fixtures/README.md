# Low-Poly Street Fixtures

Seven low-poly sidewalk fixtures: red and yellow fire hydrants, steel, concrete and cast iron bollards, a row of inverted U bike racks and a wave bike rack. In this set: Red Fire Hydrant (HB-FH), Yellow Fire Hydrant (HB-FY), Steel Pipe Bollard (HB-SB), Concrete Bollard (HB-CB), Cast Iron Bollard (HB-IB), Inverted U Bike Racks (HB-BU), Wave Bike Rack (HB-BW). The main models are about 240 to 764 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). Hydrant pumper nozzles face +Z.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Street-Fixtures-all-7.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
