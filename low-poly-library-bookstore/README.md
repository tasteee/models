# Low-Poly Library and Bookstore

Low-poly library and bookstore pieces: a double-sided stack, a bookstore wall shelf, a checkout desk, a card catalog, a bookcase with a rolling ladder, a reading table with banker's lamps, a reading nook bench, a magazine rack, a display table and a book return box. In this set: Double-Sided Library Stack (LB-DS), Bookstore Wall Shelf (LB-WS), Library Checkout Desk (LB-CD), Card Catalog (LB-CC), Bookshelf with Rolling Ladder (LB-RL), Reading Table with Lamps (LB-RT), Reading Nook Bench (LB-RN), Magazine Rack (LB-MR), Bookstore Display Table (LB-DT), Book Return Box (LB-BR). The main models are about 176 to 10,504 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin). The front faces +Z. Lamp light and screens are a glowing node named Glow. One card catalog drawer slides out along Z, the rolling ladder tilts about X on its rail, and the book drop flap swings down about X.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Library-and-Bookstore-all-10.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
