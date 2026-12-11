# Low-Poly Candy and Ice Cream Shop

Low-poly candy and ice cream shop pieces: an ice cream dipping cabinet, a candy bin wall, a gumball machine, a spiral gumball tower, a parlor table with heart-back chairs, a cone display stand, a soft-serve machine, a giant lollipop display, a candy jar shelf, a sundae bar counter and an ice cream pushcart. In this set: Ice Cream Dipping Cabinet (CI-DF), Candy Bin Wall (CI-BW), Gumball Machine (CI-GM), Spiral Gumball Tower (CI-GT), Parlor Table with Heart-back Chairs (CI-PT), Cone Display Stand (CI-CD), Soft-serve Machine (CI-SS), Giant Lollipop Display (CI-LD), Candy Jar Shelf (CI-JS), Sundae Bar Counter (CI-SC), Ice Cream Cart (CI-IC). The main models are about 2,432 to 11,740 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Sneeze guards, bins, jars, globes and sundae glasses are Glass nodes and the soft-serve display is a Screen node. The gumball cranks and cart wheels spin, the soft-serve handles pull down and the cart lids open.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Candy-and-Ice-Cream-Shop-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
