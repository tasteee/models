# Low-Poly Christmas Indoor Decor

Twelve low-poly indoor pieces: a stocking, stocking trio, fireplace with mantel, tabletop nutcracker, candle trio, advent wreath, poinsettia, mistletoe, gingerbread house, hot cocoa, cookies and milk and a candy cane jar. In this set: Christmas Stocking (XN-ST), Stocking Trio on Holders (XN-S3), Fireplace with Mantel (XN-FP), Tabletop Nutcracker (XN-NC), Candle Trio (XN-CT), Advent Wreath (XN-AW), Poinsettia (XN-PS), Mistletoe (XN-MT), Gingerbread House (XN-GH), Hot Cocoa Mug (XN-HC), Cookies and Milk for Santa (XN-CM), Candy Cane Jar (XN-CJ). The main models are about 168 to 2,546 triangles, in the same low-poly style as the other low-poly sets. Tagged `christmas`, `low-poly` and `claude`.

Most models are floor-center (centered, sitting on the surface). The stocking uses a wall origin (back at Z=0). The stocking trio origin is the mantel top front edge, and the mistletoe origin is the ceiling hook; both hang below it. Parts are nodes: `Body`, `Trim`, `Details` and `Glow` (candle flames and fire, with `flame-N` and `light-fire` points in the sidecar).

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly`, `claude` and `christmas`.

See the [rendered lineup](Low-Poly-Christmas-Indoor-Decor-all-12.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
