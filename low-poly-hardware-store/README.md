# Low-Poly Hardware Store and Lumber Yard

Low-poly hardware store and lumber yard pieces: a cantilever lumber rack loaded with boards, a paint can shelf unit, a paint mixing station, a key cutting machine on a counter, a tool aisle pegboard gondola, a pair of sawhorses with a plank, a plywood panel cart, a bolt bin drawer cabinet, a rope and chain spool rack, a ladder display rack and a stack of orange hardware buckets. In this set: Cantilever Lumber Rack (HW-LR), Paint Can Shelf Unit (HW-PS), Paint Mixing Station (HW-PM), Key Cutting Machine on Counter (HW-KC), Tool Aisle Pegboard Gondola (HW-TG), Pair of Sawhorses with a Plank (HW-SH), Plywood Panel Cart (HW-PC), Bolt Bin Drawer Cabinet (HW-BB), Rope and Chain Spool Rack (HW-RC), Ladder Display Rack (HW-LD), Stack of Orange Hardware Buckets (HW-BK). The main models are about 960 to 14,268 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The tint dispenser screen is its own Screen node. The tint turret turns, the shaker door opens, the key cutter spins and its carriage tilts, the panel cart casters and the rope reels spin, and two bolt bin drawers slide.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Hardware-Store-and-Lumber-Yard-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
