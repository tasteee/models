# Low-Poly Mining Camp

Low-poly mining camp: a timber-framed mine entrance in a rocky hillside, a straight mine rail section, an ore cart on rails, a miner's lantern post, a pickaxe and shovel rack, an ore pile with gold, a glowing crystal cluster, a dynamite crate with a plunger detonator, a mine support timber set, a gold sluice box and a windlass hoist over a shaft. In this set: Mine Entrance (MC-ME), Straight Mine Rail (MC-RS), Ore Cart on Rails (MC-OC), Miner's Lantern Post (MC-LP), Pickaxe and Shovel Rack (MC-TR), Ore Pile with Gold (MC-OP), Crystal Cluster (MC-CC), Dynamite Crate and Plunger (MC-DB), Mine Support Timber Set (MC-TS), Gold Sluice Box (MC-SB), Windlass Hoist over Shaft (MC-WH). The main models are about 1,020 to 5,092 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the ground (floor-center origin), sized like the real thing. The front faces +Z; rail pieces run along Z with a 0.6 m gauge. The ore cart wheels each spin and the windlass crank turns. Lantern flames, the cap lamp and the crystals are their own Glow node, lantern globes are Glass and the sluice water is Water.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Mining-Camp-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
