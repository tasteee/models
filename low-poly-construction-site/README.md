# Low-Poly Construction Site

Low-poly construction site pieces: a traffic cone, a channelizer drum, an A-frame barricade, a jersey barrier, a scaffolding tower, a portable toilet, a cement mixer, a lumber stack, a temporary fence panel, a roll-off dumpster and a road work sign stand. In this set: Traffic Cone (CS-TC), Channelizer Drum (CS-DR), A-Frame Barricade (CS-AB), Jersey Barrier (CS-JB), Scaffolding Tower (CS-SF), Portable Toilet (CS-PT), Cement Mixer (CS-CM), Lumber Stack (CS-LS), Temporary Fence Panel (CS-FP), Roll-Off Dumpster (CS-DM), Road Work Sign Stand (CS-RS). The main models are about 124 to 1,236 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the ground (floor-center origin). The front faces +Z. Warning lights and flashers are a glowing node named Lights. The portable toilet door swings about Y on its hinge and the mixer drum spins about its tilted axis.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Construction-Site-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
