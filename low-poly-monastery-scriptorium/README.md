# Low-Poly Monastery Scriptorium

Low-poly monastery scriptorium pieces: a slanted scribe desk, a tall lectern with an open book, a chained book shelf, an illuminated manuscript display case, a tall iron candle stand, a bell in a wooden frame, a stone cloister arcade segment, a refectory table with benches, a pigment grinding table, a plank cot in a cell and a parchment stretching frame. In this set: Slanted Scribe Desk (MS-SD), Tall Lectern with Open Book (MS-LT), Chained Book Shelf (MS-CB), Illuminated Manuscript Display Case (MS-MC), Tall Iron Candle Stand (MS-CS), Bell in Wooden Frame (MS-BF), Stone Cloister Arcade Segment (MS-CA), Refectory Table with Benches (MS-RT), Pigment Grinding Table (MS-PG), Plank Cot in a Cell (MS-CC), Parchment Stretching Frame (MS-PF). The main models are about 1,740 to 7,752 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The display case 'Lid' swings about X on its back hinge with 'Lid glass' nested inside; the bell, headstock and wheel are one 'Bell' node swinging about X on its gudgeons; the cell chest 'Lid' opens about X on its back hinge. Candle flames are a Flames node, the lime water in the parchment bucket is a Water node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Monastery-Scriptorium-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
