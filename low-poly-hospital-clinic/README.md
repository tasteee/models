# Low-Poly Hospital and Clinic

Low-poly hospital and clinic pieces: a hospital bed, an exam table, an IV stand with pump, a wheelchair, waiting room chairs, a crash cart, a privacy screen, a vitals monitor, a gurney and a clinic reception desk. In this set: Hospital Bed (HC-HB), Exam Table (HC-ET), IV Stand with Pump (HC-IV), Wheelchair (HC-WC), Waiting Room Chairs (HC-WR), Crash Cart (HC-CC), Privacy Screen (HC-PS), Vitals Monitor on Stand (HC-VM), Gurney (HC-GU), Clinic Reception Desk (HC-RD). The main models are about 316 to 1,136 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin). The front faces +Z. Screens are a glowing node named Screen. The bed head section and exam back rest tilt about X, the bed rails fold down, the wheelchair wheels spin about X, and the crash cart drawers slide out along Z.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Hospital-and-Clinic-all-10.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
