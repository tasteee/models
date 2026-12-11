# Low-Poly Dog Park and Agility Course

Low-poly dog park and agility pieces: an agility A-frame, a dog walk, a tire jump, weave poles, a winged bar jump, a curved tunnel, a pause table, a teeter-totter, a dog park water fountain with a paw basin, a waste bag station and a double-gated entry. In this set: Agility A-Frame (DP-AF), Agility Dog Walk (DP-DW), Agility Tire Jump (DP-TJ), Agility Weave Poles (DP-WP), Agility Bar Jump with Wings (DP-BJ), Agility Tunnel (DP-TN), Agility Pause Table (DP-PT), Agility Teeter-Totter (DP-TT), Dog Park Water Fountain (DP-WF), Dog Waste Bag Station (DP-WB), Double-Gated Dog Park Entry (DP-EG). The main models are about 1,436 to 8,260 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The teeter-totter Board rests tipped and seesaws about Z on its axle; the waste station Lid lifts about X on its back hinge; the entry Gate outer and Gate inner swing about Y. Fountain and basin water are Water nodes.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Dog-Park-and-Agility-Course-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
