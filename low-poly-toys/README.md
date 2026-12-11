# Low-Poly Toys

Seventeen low-poly toys: building blocks, a block tower, a teddy bear, a plush bunny, a plush dinosaur, a wooden train set, a playground ball, a kite, stacking rings, a shape sorter, a toy xylophone, a toy dump truck, a pull-along duck, a jack-in-the-box, a spinning top, a toy drum and a toy robot. In this set: Building Blocks (KT-BL), Block Tower (KT-BT), Teddy Bear (KT-TB), Plush Bunny (KT-PB), Plush Dinosaur (KT-PD), Wooden Train Set (KT-TR), Playground Ball (KT-PG), Kite (KT-KI), Stacking Rings (KT-SR), Shape Sorter (KT-SS), Toy Xylophone (KT-XY), Toy Dump Truck (KT-DT), Pull-Along Duck (KT-PL), Jack-in-the-Box (KT-JB), Spinning Top (KT-ST), Toy Drum (KT-DR), Toy Robot (KT-RO). The main models are about 336 to 1,964 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real toy. The front faces +Z. Moving parts are separate nodes listed as joints: the truck bed tips about X on its rear hinge, the truck and duck axles roll about X, the jack-in-the-box lid closes about X and its crank turns, and the robot arms swing about X at the shoulders.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Toys-all-17.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
