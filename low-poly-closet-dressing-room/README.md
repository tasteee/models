# Low-Poly Closet and Dressing Room

Low-poly closet and dressing room pieces: a walk-in closet shelving unit, a rotating shoe tower, a Hollywood makeup vanity, a tri-fold dressing mirror, a garment bag rack, a tie and belt rack, a suit valet stand, a jewelry armoire, a closet island, hat and bag wall hooks and a folding dressing screen. In this set: Walk-in Closet Shelving (CD-WS), Rotating Shoe Tower (CD-ST), Hollywood Makeup Vanity (CD-MV), Tri-Fold Dressing Mirror (CD-TM), Garment Bag Rack (CD-GR), Tie and Belt Rack (CD-TB), Suit Valet Stand (CD-VS), Jewelry Armoire (CD-JA), Closet Island (CD-CI), Hat and Bag Wall Hooks (CD-HH), Folding Dressing Screen (CD-DS). The main models are about 700 to 7,004 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Wall pieces (tie and belt rack, hat and bag hooks) have their back at the wall and their lowest point at the origin. The shoe tower carousel spins; the mirror wings, screen panels and armoire doors swing; the armoire lid lifts; vanity and island drawers slide out. Vanity bulbs and the closet LED strip are Glow nodes; the island top, perfume bottles and clear garment bag are Glass.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Closet-and-Dressing-Room-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
