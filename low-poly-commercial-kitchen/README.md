# Low-Poly Commercial Kitchen

Low-poly commercial kitchen pieces: a six-burner range with an oven, a stainless prep table, a walk-in cooler door section, a wall exhaust hood, a three-compartment dish sink, a sheet pan rack, a twin-basket deep fryer, a heated pass shelf with a ticket rail, a hood-type dish machine, a stock pot range and a two-door reach-in fridge. In this set: Six-Burner Restaurant Range (CK-RG), Stainless Prep Table (CK-PT), Walk-In Cooler Door (CK-WC), Wall Exhaust Hood (CK-HD), Three-Compartment Dish Sink (CK-SK), Sheet Pan Rack (CK-PR), Twin-Basket Deep Fryer (CK-FR), Heated Pass Shelf (CK-PS), Hood-Type Dish Machine (CK-DM), Stock Pot Range (CK-SP), Two-Door Reach-In Fridge (CK-RF). The main models are about 884 to 6,140 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The exhaust hood hangs at 2 m on its own stainless wall panel, so its origin is at the floor. The oven door drops open, the walk-in, fryer and fridge doors swing, and the dish machine hood slides up. Flames, heat lamps, hood lights and pilot lights are in Glow, displays in Screen, the walk-in window in Door glass and sink water in Water.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Commercial-Kitchen-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
