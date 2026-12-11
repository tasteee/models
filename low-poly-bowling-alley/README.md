# Low-Poly Bowling Alley

Low-poly bowling alley pieces: a lane section, a pin deck with ten pins, a single pin, a ball return, a ball rack, overhead score screens, bowlers' seating with a console, a shoe rental counter, a pinsetter masking unit, a pair of bowling shoes and a trophy case. In this set: Bowling Lane Section (BA-LN), Bowling Pin Deck (BA-PD), Bowling Pin (BA-PN), Bowling Ball Return (BA-BR), Bowling Ball Rack (BA-RK), Bowling Score Screens (BA-SC), Bowler Bench and Console (BA-BB), Shoe Rental Counter (BA-SR), Pinsetter Masking Unit (BA-MK), Bowling Shoes (BA-SH), Bowling Trophy Case (BA-TC). The main models are about 608 to 15,560 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z; lane pieces run along Z with the foul line toward +Z. Glass, lit panels and score screens are their own nodes, and the pins on the pin deck are their own node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Bowling-Alley-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
