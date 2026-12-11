# Low-Poly Farm Gear

Seven low-poly farm and garden pieces: a wheelbarrow, a milk can, a square cedar raised bed, a long metal raised bed, a pitchfork, feed sacks on a pallet and a scarecrow. In this set: Wheelbarrow (FG-WB), Milk Can (FG-MC), Square Raised Garden Bed (FG-RS), Long Metal Raised Bed (FG-RL), Pitchfork (FG-PF), Feed Sacks on Pallet (FG-FS), Scarecrow (FG-SC). The main models are about 206 to 1,236 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). The front faces +Z. The wheelbarrow wheel and the milk can lid are their own nodes; the wheel has a continuous joint about X.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Farm-Gear-all-7.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
