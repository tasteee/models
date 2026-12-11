# Low-Poly Warehouse

Low-poly warehouse pieces: a shrink-wrapped pallet, a pallet racking bay, a pallet jack, a cardboard box stack, a hand truck, a roller conveyor, a loading dock door, a safety guard rail, a shipping crate and a pallet floor scale. In this set: Shrink-Wrapped Pallet (WH-WP), Pallet Racking (WH-PR), Pallet Jack (WH-PJ), Cardboard Box Stack (WH-BS), Hand Truck (WH-HT), Roller Conveyor (WH-RC), Loading Dock Door (WH-LD), Safety Guard Rail (WH-SR), Shipping Crate (WH-SC), Pallet Floor Scale (WH-FS). The main models are about 196 to 3,036 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin). The front faces +Z. The dock door slides up along Y, the pallet jack handle tilts about X, the dock light is a glowing node named Lights and the scale readout a node named Screen.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Warehouse-all-10.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
