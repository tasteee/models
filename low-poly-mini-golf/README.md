# Low-Poly Mini Golf

Low-poly mini golf pieces: a straight green with cup and flag, an L-shaped corner green, a windmill hole, a loop-the-loop hole, a castle hole with a drawbridge, a volcano hole, a bridge hole over a stream, a giant frog hole, a hole 18 ball-return box, a putter and ball rack and a scorecard and pencil stand. In this set: Mini Golf Straight Green (MG-ST), Mini Golf Corner Green (MG-CN), Mini Golf Windmill Hole (MG-WM), Mini Golf Loop-the-Loop Hole (MG-LL), Mini Golf Castle Hole (MG-CS), Mini Golf Volcano Hole (MG-VO), Mini Golf Bridge Hole (MG-BR), Mini Golf Giant Frog Hole (MG-FR), Mini Golf Hole 18 Ball Return (MG-RT), Mini Golf Putter and Ball Rack (MG-PR), Mini Golf Scorecard Stand (MG-SC). The main models are about 2,016 to 7,984 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the ground (floor-center origin), sized like the real thing; holes are about 1 m wide and 3.6 m long with the tee at the front (+Z) and the cup at the back. The windmill Blades spin about Z; the castle Drawbridge raises about X at its hinge. Water (moat and stream) is a Water node; the volcano lava and the hole 18 marquee bulbs are Glow nodes.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Mini-Golf-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
