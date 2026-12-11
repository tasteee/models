# Low-Poly Stadium

Low-poly stadium pieces: a tiered seating section, a scoreboard, a baseball dugout, a press box on stilts, a concession cart, a floodlight tower, a turnstile gate, a football goal post, a team bench with cooler, a field-side ad board and a ticket windows facade. In this set: Stadium Seating Section (ST-SS), Stadium Scoreboard (ST-SB), Baseball Dugout (ST-DG), Stadium Press Box (ST-PB), Stadium Concession Cart (ST-CC), Stadium Light Tower (ST-LT), Stadium Turnstile Gate (ST-TG), Football Goal Post (ST-GP), Team Bench with Cooler (ST-TB), Field-side Ad Board (ST-AB), Stadium Ticket Windows (ST-TW). The main models are about 796 to 8,760 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the ground (floor-center origin), sized like the real thing. The front faces +Z. The scoreboard, ad board and turnstile scanners have Screen nodes, the floodlights and ticket sign bulbs are Lights nodes, and the press box and ticket windows have Glass nodes. The cart wheels and turnstile rotors spin and the ice chest lid opens.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Stadium-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
