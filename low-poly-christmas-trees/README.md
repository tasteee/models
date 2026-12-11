# Low-Poly Christmas Trees

A fresh low-poly take on the Christmas tree: full, slim and flocked trees, each decorated and bare, plus tabletop, porch, sparse, tinsel, topiary and outdoor spruce trees, a tree skirt and two toppers. In this set: Decorated Full Christmas Tree (XT-FD), Bare Full Christmas Tree (XT-FB), Decorated Slim Christmas Tree (XT-SD), Bare Slim Christmas Tree (XT-SB), Decorated Flocked Christmas Tree (XT-KD), Bare Flocked Christmas Tree (XT-KB), Tabletop Christmas Tree (XT-TT), Potted Porch Christmas Tree (XT-PP), Sparse Little Christmas Tree (XT-SL), Silver Tinsel Christmas Tree (XT-TN), Lit Porch Topiary (XT-TP), Snowy Lit Spruce (XT-SS), Christmas Tree Skirt (XT-SK), Lit Star Tree Topper (XT-ST), Angel Tree Topper (XT-AN). The main models are about 76 to 6,112 triangles, in the same low-poly style as the other low-poly sets. Tagged `christmas`, `low-poly` and `claude`.

Each model is centered on X and Z and sits on the floor (floor-center origin). Parts are nodes: `Tree`, `Snow`, `Ornaments`, `Bulbs`, `Topper`, `Glow` and `Stand and skirt`. Bulbs use one glowing material per color (`Bulbs red · <name>` and so on), and the star and halo glow is the `Glow` node, so a game can switch lights on and off or recolor them by material name.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly`, `claude` and `christmas`.

See the [rendered lineup](Low-Poly-Christmas-Trees-all-15.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
