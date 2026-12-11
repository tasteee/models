# Low-Poly Patio Sets

Eight low-poly patio pieces: a bistro set, a square and a round dining set, a bar height set, a wicker conversation set, a market umbrella, a cantilever umbrella and a hammock with its stand. In this set: Bistro Set (PA-BI), Square Dining Set (PA-SQ), Round Dining Set (PA-RD), Bar Height Set (PA-BR), Wicker Conversation Set (PA-CV), Market Umbrella (PA-MU), Cantilever Umbrella (PA-CU), Hammock with Stand (PA-HM). The main models are about 640 to 4,760 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). A set is one model with its table in the middle and its chairs around it; the table is the `Table` node, the chair frames are `Chairs` and the seats and cushions are `Seats and cushions`. Umbrella canopies are their own `Canopy` node, and the hammock bed is `Hammock bed`.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Patio-Sets-all-8.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
