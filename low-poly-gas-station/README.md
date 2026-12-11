# Low-Poly Gas Station

Low-poly gas station pieces for the forecourt and the shop: a fuel dispenser, a pump island, a canopy section, a price sign pylon, an ice chest, a snack gondola, a cooler wall, a checkout counter, a coffee station, an air and water machine and a trash and squeegee station. In this set: Fuel Pump Dispenser (GS-PD), Pump Island (GS-PI), Forecourt Canopy Section (GS-CN), Price Sign Pylon (GS-PS), Ice Chest Merchandiser (GS-IC), Snack Rack Gondola (GS-SR), Cooler Wall Section (GS-CW), Checkout Counter (GS-CC), Coffee Station (GS-CF), Air and Water Machine (GS-AW), Trash and Squeegee Station (GS-TS). The main models are about 1,388 to 21,984 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Glass, lit signs, LED prices, canopy lights and screens are their own nodes. The ice chest doors and one cooler door swing open.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Gas-Station-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
