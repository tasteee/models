# Low-Poly Art Studio and Craft Room

Low-poly art studio and craft room pieces: an H-frame studio easel with a painted canvas, a pottery wheel, a small electric kiln, a rolling paint cart, a drafting table with a tilting top, a treadle sewing machine table, a yarn and fabric cubby shelf, a canvas storage rack, a paint-splattered stool with a palette, a clay bust on a banding stand and a craft supply pegboard. In this set: H-Frame Studio Easel with Canvas (AS-EZ), Pottery Wheel (AS-PW), Small Electric Kiln (AS-KL), Rolling Paint Cart (AS-PC), Drafting Table (AS-DT), Treadle Sewing Machine Table (AS-SM), Yarn and Fabric Cubby Shelf (AS-YC), Canvas Storage Rack (AS-CS), Paint-Splattered Stool and Palette (AS-ST), Clay Bust on Banding Stand (AS-SS), Craft Supply Pegboard (AS-PB). The main models are about 1,488 to 7,790 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing; the pegboard's origin is at the bottom of its board for wall mounting. The front faces +Z. The pottery wheel head (with its pot) and the sculpture turntable (with its bust) spin about Y, the kiln lid swings up on its rear hinge, the drafting table top tilts on its front hinge, and the sewing machine flywheel and handwheel spin. Pilot lamps are a Glow node and bucket and jar water a Water node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Art-Studio-and-Craft-Room-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
