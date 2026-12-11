# Low-Poly Utility Room

Low-poly laundry and utility room pieces to go with the washers and dryers in Low-Poly Laundry: a utility sink, a drying rack, a water heater, a gas furnace, a breaker panel, a sorter cart, a mop bucket, a detergent shelf, a wicker hamper and a folding table. In this set: Utility Sink (UT-US), Folding Drying Rack (UT-DR), Tank Water Heater (UT-WH), Gas Furnace (UT-GF), Breaker Panel (UT-BP), Laundry Sorter Cart (UT-LS), Mop Bucket with Wringer (UT-MB), Detergent Shelf (UT-DS), Wicker Hamper (UT-HA), Laundry Folding Table (UT-FT). The main models are about 330 to 1,224 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Water is its own node. The furnace and breaker panel doors swing on their hinges, and the hamper lid lifts.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Utility-Room-all-10.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
