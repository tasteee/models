# Low-Poly Diner and Fast Food

Low-poly retro diner and fast food pieces: a chrome-trimmed diner counter, a red vinyl booth pair with a table, a milkshake mixer, a soda fountain, a burger order counter with a menu board, a neon DINER sign, a revolving pie display, a tray return trash bin, a ketchup and mustard caddy, a drive-up menu sign and a diner coffee brewer. In this set: Retro Diner Counter (DN-CT), Red Vinyl Diner Booth (DN-BT), Milkshake Mixer (DN-MS), Soda Fountain (DN-SF), Burger Order Counter with Menu Board (DN-OC), Neon Diner Sign (DN-NS), Revolving Pie Display (DN-PC), Tray Return Trash Bin (DN-TR), Ketchup and Mustard Caddy (DN-KM), Drive-up Menu Sign (DN-DM), Diner Coffee Brewer (DN-CB). The main models are about 1,076 to 5,300 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Cake domes, pie domes, shakers, glasses, syrup jars and coffee decanters are Glass nodes, the neon tubes a Glow node and the menu boards and register displays Screen nodes. The milkshake spindles and pie carousel spin, the soda taps pull forward, the trash flap pushes in and its bin door swings open, and the coffee brew funnel slides out.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Diner-and-Fast-Food-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
