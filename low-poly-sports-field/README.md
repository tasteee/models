# Low-Poly Sports Field

Six low-poly sports field pieces: a portable basketball hoop, a full-size soccer goal, a tennis net, a volleyball net, four-row bleachers and a hockey goal. In this set: Portable Basketball Hoop (SF-BH), Soccer Goal (SF-SG), Tennis Net (SF-TN), Volleyball Net (SF-VN), Bleachers (SF-BL), Hockey Goal (SF-HG). The main models are about 808 to 2,600 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin), at real sizes (soccer goal 7.32 x 2.44 m, rim at 3.05 m, tennis net 0.914 m at the center). Goals and the hoop face -Z. Nets are their own node so the game can hide or recolor them.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Sports-Field-all-6.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
