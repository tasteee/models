# Low-Poly Christmas Village

Six low-poly tabletop village pieces at display scale (18 to 41 cm): cottage, toy shop, bakery, church, skating pond and a lamppost with a tree. In this set: Village Cottage (XV-CT), Village Toy Shop (XV-TS), Village Bakery (XV-BK), Village Church (XV-CH), Village Skating Pond (XV-SP), Village Lamppost and Tree (XV-LP). The main models are about 312 to 940 triangles, in the same low-poly style as the other low-poly sets. Tagged `christmas`, `low-poly` and `claude`.

Each piece sits on its own snowy base, centered, with the bottom at Y=0 (floor-center origin). Windows are a `Glow` node with one glowing `Windows · <name>` material, so a game can switch them on at night.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly`, `claude` and `christmas`.

See the [rendered lineup](Low-Poly-Christmas-Village-all-6.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
