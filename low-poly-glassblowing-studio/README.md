# Low-Poly Glassblowing Studio

Low-poly glassblowing studio pieces: a glory hole reheating furnace, a glass melting furnace, a glass annealer oven, a gaffer's bench with blowpipe, a marver table with frit, a blowpipe rack with pipe warmer, a coloured glass rod rack, a finished vase display shelf, a flat lap cold-work grinder, a jacks tool stand with bucket and a glass ornament tree display. In this set: Glory Hole Reheating Furnace (GB-GH), Glass Melting Furnace (GB-MF), Glass Annealer Oven (GB-AN), Gaffer's Bench with Blowpipe (GB-BN), Marver Table with Frit (GB-MV), Blowpipe Rack with Pipe Warmer (GB-PR), Coloured Glass Rod Rack (GB-CR), Finished Vase Display Shelf (GB-VS), Flat Lap Cold-Work Grinder (GB-FL), Jacks Tool Stand with Bucket (GB-TS), Glass Ornament Tree Display (GB-OT). The main models are about 1,396 to 8,124 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The melting furnace door swings up about X on its top hinge and the annealer door drops open about X on its bottom hinge; the gaffer bench blowpipe (with its glowing gather nested under it) spins about X and the flat lap wheel spins about Y. Molten glass, readouts and lamps are Glow nodes; blown pieces, rods, jars, the drip bottle and ornaments are Glass nodes; bucket and bottle water are Water nodes.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Glassblowing-Studio-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
