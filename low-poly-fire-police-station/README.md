# Low-Poly Fire and Police Station

Low-poly fire station and police station pieces, with no vehicles: a slide pole, a gear locker, a hose rack, a hose reel, a bunk bed, a front desk, a holding cell, a barricade, a dispatch console and a booking photo wall. In this set: Fire Station Pole (FP-PL), Turnout Gear Locker (FP-TL), Fire Hose Rack (FP-HR), Fire Hose Reel Cart (FP-HL), Firehouse Bunk Bed (FP-BB), Police Front Desk (FP-FD), Holding Cell (FP-HC), Police Barricade (FP-PB), Dispatch Console (FP-DC), Booking Photo Wall (FP-MB). The main models are about 288 to 2,220 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Screens, flashers and lights are their own nodes. The cell door swings on its hinge and the hose reel spins.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Fire-and-Police-Station-all-10.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
