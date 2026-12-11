# Low-Poly Science Lab

Low-poly science lab pieces: a lab bench with a sink and reagent shelf, a fume hood, a compound microscope, a benchtop centrifuge, a glassware set, a test tube rack, a Bunsen burner on a tripod, an eye wash station, a periodic table board, a lab stool and a flammables safety cabinet. In this set: Lab Bench with Sink (SL-LB), Fume Hood (SL-FH), Compound Microscope (SL-MS), Benchtop Centrifuge (SL-CF), Lab Glassware Set (SL-GW), Test Tube Rack (SL-TR), Bunsen Burner and Tripod (SL-BB), Eye Wash Station (SL-EW), Periodic Table Board (SL-PT), Lab Stool (SL-ST), Flammables Safety Cabinet (SL-SC). The main models are about 1,312 to 6,048 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing; the benchtop pieces sit on their own base. The front faces +Z. Glass, liquids, lights, flames and screens are their own nodes. The fume hood sash slides up, the centrifuge lid opens and its rotor spins, the microscope nosepiece turns, the stool seat swivels and the safety cabinet doors swing open.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Science-Lab-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
