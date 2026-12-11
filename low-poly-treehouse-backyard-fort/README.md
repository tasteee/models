# Low-Poly Treehouse and Backyard Fort

Low-poly treehouse and backyard fort pieces: a treehouse clubhouse around a trunk, a trapdoor platform with a rope ladder, a tire swing on a tree, a rope bridge segment, a log fort wall with a flag, a keep-out clubhouse sign, a play platform with a slide, a crate table and seats, a pipe periscope on a post, a pulley bucket post and a backyard lookout tower. In this set: Treehouse Clubhouse (TH-TC), Trapdoor Platform with Rope Ladder (TH-RL), Tire Swing on Tree (TH-TS), Rope Bridge Segment (TH-RB), Log Fort Wall with Flag (TH-FW), Keep Out Clubhouse Sign (TH-CS), Play Platform with Slide (TH-SP), Crate Table and Seats (TH-CT), Pipe Periscope on Post (TH-PS), Pulley Bucket Post (TH-PB), Backyard Lookout Tower (TH-LT). The main models are about 1,792 to 7,818 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the ground (floor-center origin), sized like the real thing. The front faces +Z. The crate table lantern light is a Glow node with its glass in a Glass node, and the periscope mirrors are a Glass node. The clubhouse door swings open, the trapdoor hatch closes and the rope ladder sways, the tire swing sways, the fort and tower flags swing, the periscope turns and the pulley wheel spins.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Treehouse-and-Backyard-Fort-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
