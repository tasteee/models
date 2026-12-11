# Low-Poly Tavern and Inn

Low-poly medieval fantasy tavern and inn pieces: a trestle table with benches, a stone hearth with a roasting spit, an ale cask rack, a wagon-wheel candle chandelier, a hanging inn sign on a bracket post, a straw-mattress inn bed, a washstand with jug and basin, a tankard dresser, a stew cauldron on a tripod, an innkeeper's counter with ledger and room keys, and a fireside settle bench. In this set: Tavern Trestle Table with Benches (TI-TT), Stone Hearth with Roasting Spit (TI-HF), Ale Cask Rack (TI-CR), Wagon Wheel Candle Chandelier (TI-CH), Hanging Inn Sign on Bracket Post (TI-SG), Straw-Mattress Inn Bed (TI-BD), Washstand with Jug and Basin (TI-WS), Tankard Dresser (TI-TS), Stew Cauldron on Tripod (TI-SC), Innkeeper's Counter (TI-IC), Fireside Settle Bench (TI-ST). The main models are about 1,484 to 6,078 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing; the chandelier's origin is at the bottom of its hub. The front faces +Z. Candle and fire flames are a Flames glow node, the inn sign lantern light a Glow node with its panes in a Glass node, and the basin water a Water node. The hearth spit turns, the inn sign swings on its chains, the dresser doors swing open, the cauldron sways on its chain and the settle seat lid lifts.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Tavern-and-Inn-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
