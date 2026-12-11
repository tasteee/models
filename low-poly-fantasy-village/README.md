# Low-Poly Fantasy Village

Low-poly fantasy village pieces: a blacksmith forge, an anvil on a stump, a banner pole, a wooden hand cart, a notice board, a crossroads signpost, a hanging lantern post, a weapon rack, a training dummy, a chopping block with an axe and a market fruit stall. In this set: Blacksmith Forge (FV-BF), Anvil on Stump (FV-AN), Village Banner Pole (FV-BP), Wooden Hand Cart (FV-WC), Village Notice Board (FV-NB), Crossroads Signpost (FV-SP), Hanging Lantern Post (FV-LP), Weapon Rack (FV-WR), Training Dummy (FV-TD), Chopping Block with Axe (FV-CB), Market Fruit Stall (FV-MS). The main models are about 304 to 1,420 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the ground (floor-center origin). The front faces +Z. Hot coals and lantern light are a glowing node named Glow, and forge fire a node named Flames. The cart wheels spin about X.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Fantasy-Village-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
