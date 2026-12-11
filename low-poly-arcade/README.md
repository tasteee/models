# Low-Poly Arcade

Low-poly arcade and game room pieces: an upright cabinet, a racing cabinet, a pinball machine, a claw machine, a skee-ball lane, a basketball game, a dance game, capsule toy machines, a token machine and a prize counter. In this set: Upright Arcade Cabinet (AR-UC), Racing Arcade Cabinet (AR-RC), Pinball Machine (AR-PB), Claw Machine (AR-CM), Skee-Ball Lane (AR-SB), Arcade Basketball Game (AR-BB), Prize Counter (AR-PC), Token Change Machine (AR-TC), Dance Game Machine (AR-DG), Capsule Toy Machines (AR-CG). The main models are about 460 to 2,490 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Screens are a node named Screen, marquees and lit panels a node named Glow, and glass a node named Glass. The upright coin door swings on its hinge, the racing wheel turns about Z, and the claw slides down on Y.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Arcade-all-10.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
