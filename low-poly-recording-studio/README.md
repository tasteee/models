# Low-Poly Recording Studio

Low-poly recording and radio studio pieces: a mixing console desk, a vocal booth, an ON AIR light, an acoustic foam panel set, studio monitors on stands, a radio host desk, a condenser mic with pop filter, a headphone tree, an outboard gear rack, a turntable DJ table and a corner bass trap. In this set: Mixing Console Desk (RS-MC), Vocal Booth (RS-VB), On Air Light (RS-OA), Acoustic Foam Panel Set (RS-AF), Studio Monitors on Stands (RS-SM), Radio Host Desk (RS-RD), Condenser Mic with Pop Filter (RS-CM), Headphone Tree (RS-HR), Outboard Gear Rack (RS-OR), Turntable DJ Table (RS-TT), Corner Bass Trap (RS-BT). The main models are about 832 to 8,588 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Wall pieces (ON AIR light, foam panels) have their back at the wall and their lowest point at the origin. The vocal booth door swings open (Door plus Door glass) and the turntable platters spin. LEDs, meters, lights and the ON AIR lens are Glow nodes, displays are Screen nodes and booth windows are Glass / Door glass.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Recording-Studio-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
