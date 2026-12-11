# Low-Poly Detective Office

Low-poly 1940s private detective office pieces: a detective's desk with typewriter, an evidence corkboard on an easel, a frosted glass office door, a floor safe with dial, client chairs with a side table, a window with blinds and a neon sign, a case file crate with magnifier, a city wall map with pins, a press camera on a tripod, a coffee percolator side cabinet and a fingerprint kit case. In this set: Detective's Desk with Typewriter (DO-DK), Evidence Corkboard on Easel (DO-EB), Frosted Glass Office Door (DO-DR), Floor Safe with Dial (DO-SF), Client Chairs with Side Table (DO-CC), Window with Blinds and Neon Sign (DO-WN), Case File Crate with Magnifier (DO-CF), City Wall Map with Pins (DO-WM), Press Camera on Tripod (DO-PC), Coffee Percolator Side Cabinet (DO-CP), Fingerprint Kit Case (DO-FK). The main models are about 2,164 to 9,858 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The office 'Door' swings about Y on its left hinges with 'Door glass' nested inside; the safe 'Door' swings about Y on its left hinge barrels; the percolator cabinet's left 'Door' swings about Y; the fingerprint kit 'Lid' swings about X on its back hinge. The desk lamp glow and the outside neon sign are Glow nodes; window panes, the transom, the percolator knob and magnifier lenses are Glass nodes.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Detective-Office-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
