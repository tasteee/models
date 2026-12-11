# Low-Poly Fall Harvest

Low-poly fall harvest decor: a sitting scarecrow on a hay bale, a porch display with pumpkins and mums, a corn stalk bundle, a cornucopia, a leaf pile with a rake, a bushel basket of apples, a harvest wagon, a gourd centerpiece, a Welcome Fall sign, a harvest wreath and a pumpkin stack topiary. In this set: Sitting Scarecrow on Hay Bale (FH-SS), Harvest Porch Display (FH-PD), Corn Stalk Bundle (FH-CS), Cornucopia (FH-CC), Fall Leaf Pile (FH-LP), Bushel Basket of Apples (FH-BB), Harvest Wagon with Pumpkins (FH-WG), Gourd and Squash Centerpiece (FH-GC), Welcome Fall Sign (FH-WS), Harvest Wreath (FH-WR), Pumpkin Stack Topiary (FH-PT). The main models are about 2,072 to 8,942 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The wreath is built upright for a door or wall with its bottom edge at the origin. Candle flames are their own Flames node. The wagon wheels spin, its pull handle swings, and the sign board swings on its chains.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Fall-Harvest-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
