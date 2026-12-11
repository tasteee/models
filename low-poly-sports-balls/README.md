# Low-Poly Sports Balls

Eight low-poly sports items: a basketball, a soccer ball, a tennis ball, an American football, a baseball, a volleyball, a baseball bat and a tennis racket. In this set: Basketball (SB-BK), Soccer Ball (SB-SC), Tennis Ball (SB-TB), American Football (SB-FB), Baseball (SB-BB), Volleyball (SB-VB), Baseball Bat (SB-BT), Tennis Racket (SB-TR). The main models are about 180 to 1,176 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin), at real size. Balls are a single Ball node whose center is one radius above the origin.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Sports-Balls-all-8.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
