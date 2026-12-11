# Low-Poly Farm Structures

Six low-poly farm structures: a concrete stave silo, a corrugated grain bin, a wooden water tower, a farm windmill, a stone well and a hand water pump. In this set: Concrete Stave Silo (FS-SI), Corrugated Grain Bin (FS-GB), Wooden Water Tower (FS-WT), Farm Windmill (FS-WM), Stone Well (FS-WL), Hand Water Pump (FS-HP). The main models are about 480 to 3,344 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). The front faces +Z. Moving parts are separate nodes with their origin on the axle or pivot: the windmill rotor spins about Z, the well crank turns about X and the pump handle pivots about X. The sidecar lists them as joints.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Farm-Structures-all-6.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
