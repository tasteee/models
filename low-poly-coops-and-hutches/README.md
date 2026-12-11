# Low-Poly Coops and Hutches

Four low-poly animal shelters: a raised chicken coop, an A-frame coop with a wire run, a two-room rabbit hutch and a calf hutch with a pen. In this set: Raised Chicken Coop (CH-RC), A-Frame Chicken Coop with Run (CH-AF), Rabbit Hutch (CH-RH), Calf Hutch with Pen (CH-CH). The main models are about 448 to 848 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). The front faces +Z. Doors and lids that open are separate nodes with their origin on the hinge; the sidecar lists them as revolute joints.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Coops-and-Hutches-all-4.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
