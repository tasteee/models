# Low-Poly Barns

Five low-poly farm buildings: a red gambrel barn, a weathered barn with a sliding door, an open pole hay shed, a garden shed and a lean-to tool shed. In this set: Red Gambrel Barn (BA-RG), Weathered Barn with Sliding Door (BA-SD), Pole Hay Shed (BA-PH), Garden Shed (BA-GS), Lean-To Tool Shed (BA-LT). The main models are about 432 to 1,396 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). The main doors face +Z. Doors that swing are separate nodes with their origin on the hinge; the sidecar lists them as revolute joints about Y that open outward. The sliding door is its own node with a prismatic joint along X.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Barns-all-5.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
