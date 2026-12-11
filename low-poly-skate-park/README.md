# Low-Poly Skate Park

Low-poly skate park pieces: a wooden half pipe, a concrete quarter pipe, a kicker launch ramp, a flat bar grind rail, a funbox with a ledge and rail, a pyramid with a hubba ledge, a manual pad with a step-up, a concrete bowl corner, a skateboard rack, a bench with helmet cubbies and a stair set with a handrail. In this set: Skate Park Half Pipe (SK-HP), Skate Park Concrete Quarter Pipe (SK-QP), Skate Park Kicker Launch Ramp (SK-KR), Skate Park Flat Bar Grind Rail (SK-GR), Skate Park Funbox with Ledge and Rail (SK-FB), Skate Park Pyramid with Hubba Ledge (SK-PH), Skate Park Manual Pad with Step-Up (SK-MP), Skate Park Concrete Bowl Corner (SK-BC), Skate Park Skateboard Rack (SK-SR), Skate Park Bench with Helmet Cubbies (SK-BH), Skate Park Stair Set with Handrail (SK-SS). The main models are about 548 to 5,460 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z; ramps rise away from the front. The pieces are single static Body nodes with flat per-part materials and no moving parts.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Skate-Park-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
