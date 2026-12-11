# Low-Poly Martial Arts Dojo

Low-poly martial arts dojo pieces: a tatami floor section, a bokken sword stand, a wing chun wooden dummy, a makiwara striking post, a belt rank display rack, a gong on a stand, a shoji folding screen, a kamidana shrine shelf, a kick shield and pad rack, a taiko drum on a stand and a tokonoma alcove with a hanging scroll. In this set: Tatami Floor Section (DJ-TM), Bokken Sword Stand (DJ-BK), Wing Chun Wooden Dummy (DJ-WD), Makiwara Striking Post (DJ-MK), Belt Rank Display Rack (DJ-BR), Gong on Stand (DJ-GG), Shoji Folding Screen (DJ-SS), Kamidana Shrine Shelf (DJ-KZ), Kick Shield and Pad Rack (DJ-KP), Taiko Drum on Stand (DJ-TK), Tokonoma Alcove with Scroll (DJ-TA). The main models are about 1,068 to 7,064 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The gong and its mallet swing on their cords and hook, and the end panel of the shoji screen swings on its hinge.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Martial-Arts-Dojo-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
