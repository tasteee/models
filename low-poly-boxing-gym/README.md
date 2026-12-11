# Low-Poly Boxing Gym

Low-poly boxing gym pieces: a boxing ring, a heavy bag on a stand, a speed bag platform, a double-end bag frame, a glove and wrap rack, a corner stool and spit bucket, a round timer and bell post, a jump rope rack, a slip bag and slip line frame, a championship belt display case and a ringside judges' table. In this set: Boxing Ring (BX-RG), Heavy Bag on Stand (BX-HB), Speed Bag Platform (BX-SB), Double-End Bag Frame (BX-DE), Glove and Wrap Rack (BX-GR), Corner Stool and Spit Bucket (BX-CS), Round Timer and Bell Post (BX-TB), Jump Rope Rack (BX-JR), Slip Bag and Slip Line Frame (BX-SL), Championship Belt Display Case (BX-BC), Ringside Judges' Table (BX-JT). The main models are about 990 to 13,176 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The heavy bag, speed bag and slip bag each hang in a 'Bag' node that swings about X from its swivel or hook; the bell hammer swings about X from its hook; the belt case front door swings about Y with its 'Door glass' nested inside. The timer digits and lit light are a Glow node, the case light is a Glow node, and the case side and back panes are a Glass node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Boxing-Gym-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
