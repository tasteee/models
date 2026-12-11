# Low-Poly Desert Bazaar

Low-poly desert bazaar pieces: a spice stall, a rug merchant stand, a brass lantern stall, a ceramic plate rack, baskets of dates and nuts, a tiled fountain, a tea lounge with floor cushions, a fabric shade sail, a copper coffee stand, an arched doorway with a mashrabiya window and clay water jars on a stand. In this set: Spice Stall (DB-SP), Rug Merchant Stand (DB-RG), Brass Lantern Stall (DB-LS), Ceramic Plate Rack (DB-CP), Baskets of Dates and Nuts (DB-DN), Tiled Fountain (DB-FT), Tea Lounge with Floor Cushions (DB-TL), Fabric Shade Sail (DB-SS), Copper Coffee Stand (DB-CF), Arched Doorway with Mashrabiya (DB-AD), Clay Water Jars on Stand (DB-WJ). The main models are about 1,832 to 7,436 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the ground (floor-center origin), sized like the real thing. The front faces +Z. The doorway is a wall section whose two door leaves (Door L and Door R) swing open on their outer hinges. Lantern glass, brazier coals and the wall lantern are Glow nodes; fountain, jar and basin water are Water nodes.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Desert-Bazaar-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
