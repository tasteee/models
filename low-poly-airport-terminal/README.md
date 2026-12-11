# Low-Poly Airport Terminal

Low-poly airport terminal pieces: gate seating, a check-in counter with bag scale and belt, a baggage carousel section, a self check-in kiosk, a departure board, a gate podium, a security X-ray scanner, a walk-through metal detector, queue stanchions, a luggage trolley and a rolling suitcase. In this set: Gate Seating Row (AT-GS), Check-In Counter (AT-CI), Baggage Carousel Section (AT-BC), Self Check-In Kiosk (AT-KS), Departure Board (AT-DB), Gate Podium (AT-GP), Security X-Ray Scanner (AT-XR), Walk-Through Metal Detector (AT-MD), Retractable Queue Stanchions (AT-QS), Luggage Trolley (AT-LT), Rolling Suitcase (AT-RS). The main models are about 1,084 to 18,108 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Screens, display text, scanner and beacon lights are their own nodes. Trolley and suitcase wheels spin and the suitcase handle telescopes up.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Airport-Terminal-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
