# Low-Poly Lamp Posts

Seven low-poly outdoor lights: a colonial lantern post, a garden bollard, a mushroom path light, a cobra-head street light, a Victorian double-globe lamp, an acorn post lamp and an LED shoebox street light. In this set: Colonial Lantern Post (LP-CL), Garden Bollard Light (LP-BO), Mushroom Path Light (LP-MU), Cobra-Head Street Light (LP-CO), Victorian Double-Globe Street Lamp (LP-VD), Acorn Post Lamp (LP-AC), LED Shoebox Street Light (LP-SB). The main models are about 240 to 988 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). Arms and heads reach toward +Z, the street side. The glass is its own `Glass` node with its own glowing material (`Glass · <name>`), so a game can switch it on and off or recolor it in code. The sidecar `lights` list gives a point or downward spot light at each bulb.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Lamp-Posts-all-7.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
