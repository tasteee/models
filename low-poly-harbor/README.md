# Low-Poly Harbor and Fishing

Low-poly harbor and fishing pieces, with no boats: a lighthouse, two buoys, a mooring bollard, pier pilings, a net pile, a crab trap, lobster traps, a life ring post, fish crates on ice and a tackle box. In this set: Lighthouse (HB-LH), Red Nun Buoy (HB-NB), Green Can Buoy (HB-CB), Mooring Bollard (HB-MB), Pier Piling Cluster (HB-PC), Fishing Net Pile (HB-NP), Crab Trap (HB-CT), Lobster Trap Stack (HB-LT), Life Ring Post (HB-LR), Fish Crates on Ice (HB-FC), Tackle Box (HB-TB). The main models are about 356 to 1,788 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the ground (floor-center origin), sized like the real thing. Buoys sit at their float base; put the waterline where you like. Lamps are their own glow nodes. The tackle box lid swings on its hinge.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Harbor-and-Fishing-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
