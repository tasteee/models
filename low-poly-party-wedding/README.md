# Low-Poly Party and Wedding

Low-poly party and wedding pieces: a floral wedding arch, a wedding cake table, a balloon arch, a balloon bunch, a pennant banner, a dance floor section, a chiavari chair, a banquet table set for eight, a gift table, a DJ booth and a champagne tower. In this set: Floral Wedding Arch (PW-FA), Wedding Cake Table (PW-CK), Balloon Arch (PW-BA), Balloon Bunch (PW-BB), Pennant Banner (PW-PB), Dance Floor (PW-DF), Chiavari Chair (PW-CC), Banquet Table (PW-BT), Gift Table (PW-GT), DJ Booth (PW-DJ), Champagne Tower (PW-CT). The main models are about 704 to 14,058 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Glasses are their own Glass node; candle flames, LED strips and lights are Glow nodes and the laptop screen is a Screen node. The DJ platters spin and the balloon bunch sways.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Party-and-Wedding-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
