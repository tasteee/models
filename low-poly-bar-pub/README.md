# Low-Poly Bar and Pub

Low-poly bar and pub pieces: a bar counter with a brass foot rail, a beer tap tower, a back bar shelf of bottles, a high-back booth, a high table, a barrel table, a beer keg, a pool cue rack, a jukebox, a neon beer sign and a leather swivel stool. In this set: Bar Counter with Foot Rail (BP-BC), Beer Tap Tower (BP-TT), Back Bar Shelf (BP-BB), High-Back Pub Booth (BP-HB), Pub High Table (BP-HT), Barrel Table (BP-BT), Beer Keg (BP-KG), Pool Cue Rack (BP-CR), Jukebox (BP-JB), Neon Beer Sign (BP-NS), Leather Swivel Stool (BP-SS). The main models are about 1,444 to 9,002 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Glass, neon, lamps and the jukebox title strip are their own nodes. Tap handles pull forward and the stool seat swivels.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Bar-and-Pub-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
