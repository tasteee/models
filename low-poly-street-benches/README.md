# Low-Poly Street Benches

Five low-poly outdoor benches for streets and parks: a classic park bench, a modern steel city bench, a concrete block bench, a bus bench with an ad board and a divided city bench. In this set: Classic Park Bench (SB-PK), Modern Steel City Bench (SB-MC), Concrete Block Bench (SB-CB), Bus Bench with Ad Board (SB-BB), Divided City Bench (SB-DV). The main models are about 172 to 488 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). The seat faces +Z. The bus bench ad panel is its own node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Street-Benches-all-5.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
