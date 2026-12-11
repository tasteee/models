# Low-Poly Zoo and Aquarium

Low-poly zoo and aquarium pieces: a zoo enclosure fence, a big aquarium wall tank, a jellyfish tank, a touch tank, an aviary dome, a climbing rock with a dead branch, a ticket booth, a zoo map board, a feeding times sign, an animal info plaque and a zookeeper feed cart. In this set: Zoo Enclosure Fence (ZA-FN), Aquarium Wall Tank (ZA-AQ), Jellyfish Tank (ZA-JT), Touch Tank (ZA-TT), Aviary Dome (ZA-AD), Climbing Rock with Dead Branch (ZA-RP), Zoo Ticket Booth (ZA-TB), Zoo Map Board (ZA-MB), Feeding Times Sign (ZA-FT), Animal Info Plaque (ZA-IP), Zookeeper Feed Cart (ZA-FC). The main models are about 1,260 to 8,804 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The aquarium wall tank is a wall section with the tank behind it. Tank glass and the booth window are Glass, tank and pool water is Water, and the tank lights, info panel and glowing jellies are Glow. The aviary and ticket booth doors swing and the feed cart wheels spin.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Zoo-and-Aquarium-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
