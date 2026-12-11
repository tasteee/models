# Low-Poly Viking Village

Low-poly Viking village pieces: a turf-roof longhouse with dragon gables, a carved rune stone, a shield rack with spears, a carved mead-hall high seat, a fire pit with a cauldron on a tripod, a fish drying rack, a warp-weighted loom, a palisade wall with a gate, a dragon-head totem post, a helmet, mail and axe stand and ale barrels on a trestle. In this set: Turf Roof Longhouse (VK-LH), Carved Rune Stone (VK-RS), Shield Rack with Spears (VK-SR), Carved High Seat (VK-HS), Fire Pit with Cauldron (VK-FP), Fish Drying Rack (VK-FR), Warp-Weighted Loom (VK-WL), Palisade Wall with Gate (VK-PW), Dragon-Head Totem Post (VK-TP), Helmet, Mail and Axe Stand (VK-AS), Ale Barrels on a Trestle (VK-AB). The main models are about 2,456 to 17,788 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the ground (floor-center origin), sized like the real thing. The front faces +Z. The longhouse door is its own node hinged on its left edge, and the palisade has two gate leaves hinged on their outer edges; all swing open about Y. The fire pit flames and embers are a Flames glow node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Viking-Village-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
