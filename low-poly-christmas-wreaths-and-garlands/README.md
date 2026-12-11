# Low-Poly Christmas Wreaths and Garlands

Twelve low-poly Christmas wreaths, swags and garlands for doors, windows, mantels and railings. In this set: Classic Christmas Wreath (XW-CL), Berry and Pine Cone Wreath (XW-BC), Snowy Christmas Wreath (XW-SN), Pre-Lit Christmas Wreath (XW-LT), Bauble Wreath (XW-OR), Giant Lit Outdoor Wreath (XW-GT), Evergreen Door Swag (XW-SW), Mantel Garland (XW-MG), Lit Mantel Garland (XW-ML), Railing Garland (XW-RG), Window Wreath on Ribbon (XW-WN), Boxwood Wreath (XW-BX). The main models are about 1,536 to 5,496 triangles, in the same low-poly style as the other low-poly sets. Tagged `christmas`, `low-poly` and `claude`.

Wreaths, swags and mantel garlands use a `wall` origin: centered on X, bottom at Y=0, back face at Z=0, front facing +Z. The railing garland runs 2.4 m along +X from its origin at the first tie point. Parts are nodes: `Greenery`, `Snow`, `Decorations`, `Bow`, `Hanger` and `Bulbs`; bulbs glow and use one material per color.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly`, `claude` and `christmas`.

See the [rendered lineup](Low-Poly-Christmas-Wreaths-and-Garlands-all-12.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
