# Low-Poly Cafe

Low-poly cafe and restaurant pieces: a booth, a counter with a register, an espresso machine and a grinder, a pastry case, menu boards, tables with chairs and stools, and a condiment station. In this set: Cafe Booth (CF-BO), Cafe Counter with Register (CF-CC), Espresso Machine (CF-EM), Coffee Grinder (CF-CG), Pastry Display Case (CF-PC), Wall Menu Board (CF-MB), Sidewalk Chalkboard Sign (CF-AF), Cafe Table for Two (CF-TT), High-Top Table with Stools (CF-HT), Condiment Station (CF-CS). The main models are about 188 to 2,280 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing; countertop pieces sit on a counter at 0.9 to 1 m. The front faces +Z. Chairs and stools are their own nodes so they can be pushed out. Glass and the register screen are their own nodes. The condiment station door is revolute about Y on its hinge.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Cafe-all-10.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
