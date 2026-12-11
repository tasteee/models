# Low-Poly Castle and Dungeon

Low-poly castle and dungeon pieces: a throne, a wall torch, a brazier, a portcullis gate, a treasure chest, a dungeon cell, wall shackles, a suit of armor, a pillory, a tapestry and a candelabra. In this set: Royal Throne (CD-RT), Wall Torch (CD-WT), Iron Brazier (CD-IB), Portcullis Gate (CD-PG), Treasure Chest (CD-TC), Dungeon Cell (CD-DC), Wall Shackles (CD-WS), Suit of Armor (CD-SA), Pillory (CD-PL), Heraldic Tapestry (CD-HT), Floor Candelabra (CD-FC). The main models are about 364 to 3,192 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Flames are their own glow node. The portcullis slides up, and the chest lid, cell door and pillory board open.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Castle-and-Dungeon-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
