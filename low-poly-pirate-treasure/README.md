# Low-Poly Pirate Treasure

Low-poly pirate treasure: a domed treasure chest overflowing with gold, a gold coin pile with gems and a crown, a deck cannon on a wooden carriage, a cannonball stack in a shot rack, a ship's wheel on a stand, a captain's map table, a Jolly Roger flagpole, a rum barrel stack, an anchor leaning on rocks, a treasure sack spilling coins and an X-marks-the-spot dig site. In this set: Domed Pirate Treasure Chest (PT-TC), Gold Coin Pile (PT-CP), Deck Cannon (PT-DC), Cannonball Stack (PT-CB), Ship's Wheel on Stand (PT-SW), Captain's Map Table (PT-MT), Jolly Roger Flagpole (PT-JF), Rum Barrel Stack (PT-RB), Anchor on Rocks (PT-AR), Treasure Sack (PT-TS), X Marks the Spot Dig (PT-XD). The main models are about 1,484 to 10,340 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the ground (floor-center origin), sized like the real thing. The front faces +Z. The chest lid swings on its back hinge (built open), the cannon barrel elevates and its four truck wheels spin, the ship's wheel spins and the flag swings around its pole. Candle and lantern flames are their own Glow node; the rum bottles are the Glass node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Pirate-Treasure-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
