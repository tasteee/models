# Low-Poly Bakery Shop

Low-poly bakery shop fixtures and equipment: a deck oven, a spiral dough mixer, a proofing cabinet, a bread wall rack, a bread cooling rack cart, a dough sheeter, flour sacks on a pallet, a baker's bench with dough and a peel, a cake decorating turntable, a wicker bread basket display and a bread slicer. In this set: Deck Oven (BK-DO), Spiral Dough Mixer (BK-SM), Proofing Cabinet (BK-PC), Bread Wall Rack (BK-WR), Bread Cooling Rack Cart (BK-CR), Dough Sheeter (BK-DS), Flour Sacks on Pallet (BK-FS), Baker's Bench with Dough and Peel (BK-BB), Cake Decorating Turntable (BK-CT), Wicker Bread Basket Display (BK-BD), Bread Slicer (BK-BS). The main models are about 1,504 to 11,372 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Oven, mixer and proofer readouts are Glow nodes and the proofer door glass is a Door glass node parented to its door. The oven doors drop open, the mixer bowl and hook spin, the proofer door swings, the sheeter tables fold up, the cake turntable spins and the slicer lever pulls forward.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Bakery-Shop-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
