# Low-Poly Garden and Greenhouse

Low-poly garden and greenhouse pieces: a walk-in greenhouse, a potting bench, a garden tool rack, a watering can, stacks of clay pots, a hose reel cart, a rain barrel, a cold frame, a trellis arch with roses and a seedling shelf with grow lights. In this set: Small Greenhouse (GG-GH), Potting Bench (GG-PB), Garden Tool Rack (GG-TR), Watering Can (GG-WC), Clay Pots and Seed Tray (GG-PS), Hose Reel Cart (GG-HR), Rain Barrel (GG-RB), Cold Frame (GG-CF), Garden Trellis Arch (GG-TA), Seedling Shelf with Grow Lights (GG-SS). The main models are about 314 to 3,560 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the ground (floor-center origin). The front faces +Z. Glass is its own node. The greenhouse door swings about Y on its hinge, the cold frame lid lifts about X on its back hinge, and the hose reel spins about X. The grow lights are a separate glowing node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Garden-and-Greenhouse-all-10.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
