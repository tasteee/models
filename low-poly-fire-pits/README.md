# Low-Poly Fire Pits

Four low-poly backyard fire features: a stone ring fire pit, a steel bowl fire pit, a propane fire table and a clay chiminea. In this set: Stone Ring Fire Pit (FP-SR), Steel Bowl Fire Pit (FP-SB), Propane Fire Table (FP-FT), Clay Chiminea (FP-CH). The main models are about 834 to 1,698 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). The fire is its own `Flames` node with a glowing `Flames · <name>` material (the chiminea mouth glow is in the same node), so a game can hide it or swap in a particle fire. Logs and fire glass are the `Logs and fuel` node. Each sidecar lists a warm point light at the fire.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Fire-Pits-all-4.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
