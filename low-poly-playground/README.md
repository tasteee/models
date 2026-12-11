# Low-Poly Playground

Seven low-poly backyard play pieces: a swing set, a freestanding slide, a sandbox, a playhouse, a trampoline with a safety net, a seesaw and a climbing dome. In this set: Swing Set (PL-SW), Backyard Slide (PL-SL), Sandbox (PL-SB), Playhouse (PL-PH), Trampoline (PL-TR), Seesaw (PL-SS), Climbing Dome (PL-CD). The main models are about 372 to 3,200 triangles, in the same low-poly style as the low-poly furniture.

Each piece sits on the ground at its center. The two swings are `Left swing` and `Right swing` nodes pivoting on the top beam with a `swing` joint, and the seesaw board is a `Board` node with a `tilt` joint. The trampoline net is its own `Safety net` node and the sandbox sand is its own `Sand` node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Playground-all-7.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
