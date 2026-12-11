# Low-Poly Game Tables

Five low-poly rec room pieces: a ping pong table, a pool table with racked balls, a foosball table, an air hockey table and a dartboard on a stand. In this set: Ping Pong Table (GT-PP), Pool Table (GT-PT), Foosball Table (GT-FB), Air Hockey Table (GT-AH), Dartboard on a Stand (GT-DB). The main models are about 1,504 to 3,760 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the floor (floor-center origin). Loose props (paddles, balls, cue, mallets, puck, darts) are a separate Props node, so the game can hide them.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Game-Tables-all-5.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
