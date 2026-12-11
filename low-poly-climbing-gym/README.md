# Low-Poly Climbing Gym

Low-poly indoor climbing gym pieces: a top-rope wall section, an overhang bouldering wall, an auto-belay wall, a crash pad stack, a chalk bucket station, a shoe rental cubby, a campus board, a hangboard station, a rope and harness rack, a route-setting volume pallet and an LED training board. In this set: Top-Rope Wall Section (CG-TR), Overhang Bouldering Wall (CG-OB), Auto-Belay Wall (CG-AB), Crash Pad Stack (CG-CP), Chalk Bucket Station (CG-CB), Shoe Rental Cubby (CG-SC), Campus Board (CG-CA), Hangboard Station (CG-HB), Rope and Harness Rack (CG-HR), Route-Setting Volume Pallet (CG-VP), LED Training Board (CG-LB). The main models are about 1,612 to 12,612 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front (climbing face) faces +Z. The auto-belay 'Gate' swings about Y on its post; the chalk bucket 'Lid' swings about X on its back hinge and rests open. The hangboard timer digits and the LED board lights are Glow nodes.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Climbing-Gym-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
