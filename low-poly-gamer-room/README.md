# Low-Poly Gamer Room and Streaming Setup

Low-poly gamer room and streaming pieces: an L-shaped RGB gaming desk, a triple monitor arm setup, a streaming mic on a boom arm, a ring light on a stand, an RGB glass gaming PC, hex LED wall panels, a pull-up green screen, a headset stand with headset, a controller charging dock, a collectible figure shelf and a floor rocker gaming chair. In this set: L-Shaped Gaming Desk (GM-LD), Triple Monitor Arm Setup (GM-TM), Streaming Mic on Boom Arm (GM-MA), Ring Light on Stand (GM-RL), RGB Glass Gaming PC (GM-PC), Hex LED Wall Panels (GM-HX), Pull-Up Green Screen (GM-GS), Headset Stand with Headset (GM-HS), Controller Charging Dock (GM-CD), Collectible Figure Shelf (GM-FS), Floor Rocker Gaming Chair (GM-FR). The main models are about 696 to 3,624 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor or tabletop (floor-center origin), sized like the real thing. The front faces +Z. Wall pieces (hex panels, figure shelf) have their back at the wall (toward -Z) and their lowest point at the origin. Nothing moves. RGB strips, fans, LEDs and the ring light are Glow nodes, monitor and phone pictures are Screen nodes, and the PC side and front panels and the figure box window are Glass nodes.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Gamer-Room-and-Streaming-Setup-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
