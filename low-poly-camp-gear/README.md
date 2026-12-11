# Low-Poly Camp Gear

Fourteen low-poly campsite pieces: a campfire ring, a lantern, a two-burner stove, a hard cooler, a water jug, a sleeping bag laid out and one rolled, a camp chair, a camp table, a hiking backpack, a canoe paddle, a log bench, a firewood pile and a chopping block with an axe. In this set: Campfire Ring (CG-CF), Camp Lantern (CG-LN), Two-Burner Camp Stove (CG-ST), Hard Cooler (CG-CO), Water Jug (CG-WJ), Sleeping Bag (CG-SB), Rolled Sleeping Bag (CG-SR), Folding Camp Chair (CG-CC), Folding Camp Table (CG-CT), Hiking Backpack (CG-BP), Canoe Paddle (CG-PD), Log Bench (CG-LB), Firewood Pile (CG-FW), Chopping Block with Axe (CG-AX). The main models are about 220 to 984 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). The front faces +Z. The campfire flames and the lantern globe are their own `Flames` and `Glow` nodes with glowing materials, and those sidecars list a warm point light. The cooler lid and the stove lid are their own nodes, hinged at the back, listed as joints.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Camp-Gear-all-14.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
