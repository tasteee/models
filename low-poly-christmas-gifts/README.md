# Low-Poly Christmas Gifts

Eight low-poly wrapped gifts: small, tall and flat boxes, a hatbox, a gift bag, small and big piles and a stacked tower. In this set: Small Gift Box (XG-SM), Tall Gift Box (XG-TL), Flat Gift Box (XG-FL), Round Hatbox Gift (XG-HB), Gift Bag with Tissue (XG-BG), Small Gift Pile (XG-PS), Big Gift Pile (XG-PB), Gift Tower (XG-TW). The main models are about 176 to 2,072 triangles, in the same low-poly style as the other low-poly sets. Tagged `christmas`, `low-poly` and `claude`.

Each model is centered on X and Z and sits on the floor (floor-center origin). One `Gifts` node. Paper and ribbon are separate flat materials (`Paper · <name>`, `Ribbon · <name>`), so a game can rewrap them by material name.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly`, `claude` and `christmas`.

See the [rendered lineup](Low-Poly-Christmas-Gifts-all-8.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
