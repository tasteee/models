# Low-Poly Christmas Snowmen

Eight low-poly snowmen: classic, little, melting, a family of three, one with a broom, one in earmuffs, one with a glowing lantern and a tabletop figurine. In this set: Classic Snowman (XS-CL), Little Snowman (XS-SM), Melting Snowman (XS-ML), Snowman Family (XS-FM), Snowman with Broom (XS-BR), Earmuff Snowman (XS-EM), Snowman with Lantern (XS-LN), Snowman Figurine (XS-FG). The main models are about 1,038 to 3,684 triangles, in the same low-poly style as the other low-poly sets. Tagged `christmas`, `low-poly` and `claude`.

Each model is centered on X and Z and sits on the ground (floor-center origin). Parts are nodes: `Snow body`, `Face and buttons`, `Hat and scarf`, `Arms`, `Props` and `Glow` (the lantern light, with a `light-lantern` point in the sidecar).

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly`, `claude` and `christmas`.

See the [rendered lineup](Low-Poly-Christmas-Snowmen-all-8.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
