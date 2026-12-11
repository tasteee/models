# Low-Poly Trash Bins

Nine low-poly bins: wheeled trash and recycling carts, a galvanized can, a slatted park bin, a square street bin with a rain hood, a twin recycling station, a wire basket on a post, a compost bin and a small dumpster. In this set: Wheeled Trash Cart (BN-TC), Wheeled Recycling Cart (BN-RC), Galvanized Trash Can (BN-GC), Slatted Park Bin (BN-PB), Square Street Bin with Rain Hood (BN-SS), Twin Recycling Station (BN-TR), Wire Basket Bin on Post (BN-WB), Compost Bin (BN-CO), Small Dumpster (BN-DU). The main models are about 172 to 892 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). The opening or front faces +Z. Lids and doors that open are separate nodes with their origin on the hinge; the sidecar lists them as revolute joints. Carts keep their wheels in a `Wheels` node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Trash-Bins-all-9.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
