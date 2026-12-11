# Low-Poly Medieval Tournament

Low-poly medieval tournament pieces: a jousting tilt barrier, a striped pavilion tent, an archery target on an easel, a blunt jousting lance rack, a quintain practice post, a heraldic shield wall, a royal viewing stand, a heraldic banner pole trio, a ring tilt gallows, a herald trumpet stand and a tournament tally board. In this set: Jousting Tilt Barrier (MT-TB), Striped Pavilion Tent (MT-PV), Archery Target on Easel (MT-AT), Blunt Jousting Lance Rack (MT-LR), Quintain Practice Post (MT-QN), Heraldic Shield Wall (MT-SW), Royal Viewing Stand (MT-RV), Heraldic Banner Pole Trio (MT-BP), Ring Tilt Gallows (MT-RT), Herald Trumpet Stand (MT-HT), Tournament Tally Board (MT-SC). The main models are about 2,000 to 7,920 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The quintain arm spins about Y on top of its post and the ring tilt ring swings about X from its arm. No special nodes.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Medieval-Tournament-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
