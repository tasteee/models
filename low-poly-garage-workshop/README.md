# Low-Poly Garage and Workshop

Low-poly garage and workshop pieces with no vehicles: a workbench with a pegboard, a rolling tool chest, storage shelving with bins, an empty two-post car lift, an air compressor, a drill press, a table saw, a floor jack, a tire stack and a shop vac. In this set: Workbench with Pegboard (GW-WB), Rolling Tool Chest (GW-TC), Garage Shelf with Bins (GW-SB), Two-Post Car Lift (GW-CL), Air Compressor (GW-AC), Drill Press (GW-DP), Table Saw (GW-TS), Floor Jack (GW-FJ), Tire Stack (GW-TR), Shop Vac (GW-SV). The main models are about 444 to 1,396 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin). The front faces +Z. Drawers are their own nodes with prismatic joints along Z; the tool chest lid is revolute about X on its back hinge; the car lift carriages slide up along Y. The workbench light tube is a separate glowing node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Garage-and-Workshop-all-10.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
