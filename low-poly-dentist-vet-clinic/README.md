# Low-Poly Dentist and Vet Clinic

Low-poly dentist and vet clinic pieces: a dentist chair with a swinging light and tray, a wall-mounted dental x-ray arm, a dental instrument cart, an autoclave sterilizer counter, a giant tooth and toothbrush display, a vet lift exam table with a scale, a dog kennel bank, cat condo cages, a pet grooming tub, a pet floor scale and a pet treat jar counter. In this set: Dentist Chair with Light and Tray (DV-DC), Dental X-ray Arm on Wall Mount (DV-XR), Dental Instrument Cart (DV-IC), Autoclave Sterilizer Counter (DV-AC), Giant Tooth and Toothbrush Display (DV-TM), Vet Exam Table with Scale (DV-VT), Dog Kennel Bank (DV-KR), Cat Condo Cages (DV-CC), Pet Grooming Tub (DV-GT), Pet Floor Scale (DV-FS), Pet Treat Jar Counter (DV-TJ). The main models are about 1,854 to 11,554 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing; the wall x-ray arm sits with its lowest point at the origin. The front faces +Z. The operating light face is a Glow node, display digits are Screen nodes and the cotton jar and treat jars are Glass nodes. The dentist light arm and tray arm swing, the x-ray arm, forearm and tube head fold and tilt, the cart drawers slide out, the autoclave and cabinet doors, kennel and cat condo doors swing open, the giant tooth turns, the vet table top lifts, the grooming tub door swings down and the treat jar lids tip open.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Dentist-and-Vet-Clinic-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
