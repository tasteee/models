# Low-Poly Sushi and Ramen Shop

Low-poly sushi bar and ramen shop pieces: a conveyor-belt sushi counter segment, a sushi chef counter with a glass neta case, a ramen noodle boiler station, a ramen bowl set with gyoza, a noren curtain doorway, a paper lantern cluster stand, a pair of storage box stools, a sake barrel stack, a beckoning lucky cat figure, a bento display shelf and a meal ticket machine. In this set: Sushi Conveyor Counter Segment (SR-CV), Sushi Chef Counter with Neta Case (SR-CC), Ramen Noodle Boiler Station (SR-RB), Ramen Bowl Set with Gyoza (SR-BW), Noren Curtain Doorway (SR-NC), Paper Lantern Cluster Stand (SR-LC), Storage Box Stool Pair (SR-ST), Sake Barrel Stack (SR-SB), Beckoning Lucky Cat Figure (SR-LK), Bento Display Shelf (SR-BS), Meal Ticket Machine (SR-TM). The main models are about 2,084 to 13,724 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing; the ramen set and lucky cat are tabletop size. The front faces +Z. Lit parts are Glow nodes (case light, lanterns, header and buttons, pilot light), tablet and machine displays are Screen nodes, burner flames a Flames node, the dome cover, neta case, shelf sides and lids Glass nodes, and the boiler well a Water node. The boiler doors swing open, the noren panels swing, the stool lids lift and the lucky cat's paw waves.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Sushi-and-Ramen-Shop-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
