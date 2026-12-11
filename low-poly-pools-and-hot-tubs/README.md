# Low-Poly Pools and Hot Tubs

Twelve low-poly pool pieces: a rectangular and a kidney in-ground pool, a round above-ground pool, an inflatable kiddie pool, two pool ladders, a diving board, a ring float, a lounge float, an open and a covered square hot tub, and a cedar barrel hot tub. In this set: Rectangular In-Ground Pool (PO-RC), Kidney In-Ground Pool (PO-KD), Above-Ground Pool (PO-AG), Inflatable Kiddie Pool (PO-KP), In-Ground Pool Ladder (PO-LI), Above-Ground Pool Ladder (PO-LA), Diving Board (PO-DB), Ring Pool Float (PO-RF), Lounge Pool Float (PO-LF), Hot Tub (PO-HT), Covered Hot Tub (PO-HC), Cedar Barrel Hot Tub (PO-HW). The main models are about 188 to 1,984 triangles, in the same low-poly style as the low-poly furniture.

Every water surface is its own `Water` node with a flat `Water · <name>` material, so the game can hide it and swap in animated water; the sidecar `water-surface` point gives its height. The in-ground pools and the in-ground ladder use the `deck` origin: Y=0 is ground level at the coping, and the basin reaches below it, so cut the terrain under the pool. Everything else is floor-center. The covered hot tub cover is a `Cover` node hinged at the back with an `open` joint.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Pools-and-Hot-Tubs-all-12.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
