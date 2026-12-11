# Low-Poly Road Signs

Nine low-poly road signs on posts: stop, yield, speed limit 25, street name blades, one way, no parking, pedestrian crossing, do not enter and a railroad crossbuck. In this set: Stop Sign (RS-ST), Yield Sign (RS-YD), Speed Limit 25 Sign (RS-SL), Street Name Signs (RS-SN), One Way Sign (RS-OW), No Parking Sign (RS-NP), Pedestrian Crossing Sign (RS-PX), Do Not Enter Sign (RS-DE), Railroad Crossbuck (RS-RX). The main models are about 96 to 880 triangles, in the same low-poly style as the low-poly furniture.

Each model is centered on X and Z and sits on the ground (floor-center origin). Sign faces face +Z and sit at real mounting heights (about 2.1 m to the bottom of the sign). Every sign face is its own node (`Sign face`; the street names are `Street name blade A` and `Street name blade B`), built from a flat plate with flat colored layers and real lettering, so the game can swap or hide it.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Road-Signs-all-9.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
