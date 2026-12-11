# Low-Poly Onsen Bathhouse

Low-poly onsen bathhouse pieces: an open-air stone hot spring pool, a hinoki soaking tub, a washing station, a towel shelf, a getabako shoe locker, a sauna bench with stone heater, a changing room basket shelf, a tsubo-yu ceramic pot bath, an andon paper floor lantern, a hot spring entrance sign board and a retro milk bottle cooler. In this set: Open-Air Stone Hot Spring Pool (ON-RP), Hinoki Soaking Tub (ON-HT), Washing Station (ON-WS), Towel Shelf (ON-TS), Getabako Shoe Locker (ON-SL), Sauna Bench with Stone Heater (ON-SB), Changing Room Basket Shelf (ON-BS), Tsubo-yu Ceramic Pot Bath (ON-PB), Andon Paper Floor Lantern (ON-AL), Hot Spring Entrance Sign Board (ON-SG), Retro Milk Bottle Cooler (ON-MC). The main models are about 1,040 to 8,780 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The open shoe locker 'Door' swings about Y on its left hinge. Hot spring water in the pool, the hinoki tub and the pot bath is a Water node; the sauna heater vent and lamp and the andon paper panels are a Glow node; the milk cooler's sliding lids are a Glass node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Onsen-Bathhouse-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
