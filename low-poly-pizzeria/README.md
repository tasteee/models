# Low-Poly Pizzeria

Low-poly pizzeria pieces: a wood-fired dome pizza oven, a pizza peel rack, a dough prep table, a pizza topping make line, a pizza by the slice display case, a checkered table with benches, a wine bottle shelf, a cruet set, a pizza box stack, pizza serving stands and a pantry shelf. In this set: Wood-fired Dome Pizza Oven (PZ-WO), Pizza Peel Rack (PZ-PR), Dough Prep Table (PZ-DT), Pizza Topping Make Line (PZ-ML), Pizza by the Slice Display Case (PZ-SC), Checkered Pizzeria Table with Benches (PZ-CT), Wine Bottle Shelf (PZ-WR), Pizzeria Cruet Set (PZ-CR), Pizza Box Stack (PZ-PB), Pizza Serving Stands (PZ-SS), Pizzeria Pantry Shelf (PZ-PS). The main models are about 1,738 to 10,968 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The oven chamber and the heat lamp are Glow nodes, the oven fire and the table candle Flames nodes, and the display case panes, wine glasses and cruets Glass nodes. The dough table drawer slides out, the make line doors swing open and its lid closes forward, the display case rear door slides, and the top pizza box lid tips shut.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Pizzeria-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
