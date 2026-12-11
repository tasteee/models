# Low-Poly Bait and Tackle Shop

Low-poly bait and tackle shop pieces: a fishing rod floor rack, a live minnow bait tank, a live bait fridge with a glass door, a tackle lure wall, a fish cleaning station, a bobber spinner bin display, a fish weigh station, a trophy bass wall mount, a wader and boot rack, a rotomolded fishing ice chest and a dock section with cleat posts. In this set: Fishing Rod Floor Rack (BT-RR), Live Minnow Bait Tank (BT-MT), Live Bait Fridge with Glass Door (BT-BF), Tackle Lure Wall (BT-LW), Fish Cleaning Station (BT-FC), Bobber Spinner Bin Display (BT-BB), Fish Weigh Station (BT-WS), Trophy Bass Wall Mount (BT-TF), Wader and Boot Rack (BT-WB), Rotomolded Fishing Ice Chest (BT-IC), Dock Section with Cleat Posts (BT-DC). The main models are about 3,020 to 16,428 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing; the trophy bass mount rests on the bottom edge of its plaque. The front faces +Z. The minnow tank lid and the ice chest lid hinge about X at their back edges; the bait fridge door swings about Y with its Glass node nested inside; the bobber display Spinner spins about Y; the weigh station Scale node with its hanging bass swings about X from the arm. The minnow tank water is a Water node, the fridge door pane and the lure blisters are Glass nodes, and the pump light, fridge light and temperature digits are Glow nodes.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Bait-and-Tackle-Shop-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
