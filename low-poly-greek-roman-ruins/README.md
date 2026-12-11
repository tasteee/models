# Low-Poly Greek and Roman Ruins

Low-poly Greek and Roman ruin pieces: a standing Doric column, a broken Ionic column with a fallen drum and capital, a temple front portico, a crumbled wall with an arch, a marble altar with an offering fire, an amphora cluster in sand, a headless draped statue on a plinth, a mosaic floor patch, a lion spout fountain, a stone sundial and a pile of toppled capital and cornice blocks. In this set: Standing Doric Column (GR-DC), Broken Ionic Column (GR-IC), Temple Front Portico (GR-TP), Crumbled Arch Wall (GR-AW), Marble Altar with Offering Fire (GR-AL), Amphora Cluster in Sand (GR-AM), Headless Draped Statue (GR-ST), Mosaic Floor Patch (GR-MO), Lion Spout Fountain (GR-FO), Stone Sundial (GR-SD), Toppled Capital and Cornice Pile (GR-RB). The main models are about 3,088 to 10,140 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the ground (floor-center origin), sized like the real thing. The front faces +Z. The altar flames and embers are a Flames glow node; the fountain basin water and falling stream are a Water node. None of the pieces move.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Greek-and-Roman-Ruins-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
