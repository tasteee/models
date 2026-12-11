# Low-Poly Halloween

Low-poly Halloween pieces: a carved jack-o-lantern, a pumpkin patch display, two tombstones, a coffin, an inflatable ghost, a witch cauldron over a fire, a seated skeleton, a crooked lantern post, a graveyard fence and gate, a candelabra and a haunted face tree that reimagines the repo's haunted face trees. In this set: Carved Jack-o-Lantern (HW-JL), Pumpkin Patch Display (HW-PT), Rounded Tombstone (HW-TR), Cross Tombstone (HW-TC), Coffin (HW-CO), Inflatable Ghost (HW-GI), Witch Cauldron (HW-WC), Seated Skeleton (HW-SK), Crooked Lantern Post (HW-LP), Graveyard Fence and Gate (HW-FG), Spooky Candelabra (HW-CA), Haunted Face Tree (HW-HT). The main models are about 332 to 1,472 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the ground (floor-center origin). The front faces +Z. Glowing faces, lanterns and brew are a node named Glow, and fire and candle flames a node named Flames, so they can be switched on and off. The coffin lid swings up on its side hinge and the two graveyard gates swing about Y.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Halloween-all-12.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
