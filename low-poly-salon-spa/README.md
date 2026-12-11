# Low-Poly Salon and Spa

Low-poly hair salon and spa pieces: a styling chair, a shampoo station, a hood dryer, a mirror station, a trolley, a massage table, a manicure table, a pedicure chair, a towel warmer and a product shelf. In this set: Salon Styling Chair (SS-SC), Shampoo Station (SS-SH), Hood Dryer (SS-HD), Mirror Station (SS-MS), Salon Trolley (SS-TR), Massage Table (SS-MT), Manicure Table (SS-NT), Pedicure Spa Chair (SS-PC), Towel Warmer Cabinet (SS-TW), Product Display Shelf (SS-PD). The main models are about 444 to 1,868 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Bulbs and lamps are glow nodes, the pedicure water is its own node, the chair seat swivels, the dryer hood tilts and the warmer door opens.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Salon-and-Spa-all-10.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
