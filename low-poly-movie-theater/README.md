# Low-Poly Movie Theater

Low-poly movie theater pieces: a seat row, recliners, a concession counter, a popcorn machine, a ticket booth, a poster lightbox, velvet rope stanchions, a film projector, a candy case and a screen with curtains. In this set: Theater Seat Row (MT-SR), Theater Recliner Pair (MT-RP), Concession Counter (MT-CC), Popcorn Machine Cart (MT-PM), Ticket Booth (MT-TB), Movie Poster Lightbox (MT-PL), Velvet Rope Stanchions (MT-VR), Film Projector (MT-FP), Candy Display Case (MT-CD), Cinema Screen with Curtains (MT-CS). The main models are about 160 to 2,116 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Screens, bulbs and lights are their own nodes. Seat bottoms fold up, recliner footrests swing up and projector reels spin.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Movie-Theater-all-10.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
