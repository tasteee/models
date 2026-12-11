# Low-Poly Nursery

Six low-poly nursery pieces to go with the crib and kids beds: a changing table, a nursery glider with ottoman, a crib mobile, a playpen, a baby bouncer and a bassinet. In this set: Changing Table (KN-CT), Nursery Glider (KN-GL), Crib Mobile (KN-MO), Playpen (KN-PP), Baby Bouncer (KN-BO), Bassinet (KN-BA). The main models are about 932 to 1,568 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin). The front faces +Z. The glider seat is its own node with a prismatic joint along Z; the ottoman is its own node. The crib mobile clamps to a crib rail at its base, and its rotor spins about Y.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Nursery-all-6.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
