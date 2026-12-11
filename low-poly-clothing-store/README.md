# Low-Poly Clothing Store and Mall

Low-poly clothing store and mall pieces: a round chrome clothing rack, a four-way clothing rack, a slatwall display unit, a full-body mannequin in a dress, a dress form on a tripod stand, a fitting room booth, a shoe wall display, a folding display table with tees, a mall planter bench, a mall kiosk and a lit mall directory sign. In this set: Round Chrome Clothing Rack (CS-RR), Four-Way Clothing Rack (CS-FW), Slatwall Display Unit (CS-SW), Full-Body Mannequin in a Dress (CS-MQ), Dress Form on Tripod Stand (CS-DF), Fitting Room Booth (CS-FR), Shoe Wall Display (CS-SH), Folding Display Table with Tees (CS-DT), Mall Planter Bench (CS-PB), Mall Kiosk (CS-KI), Lit Mall Directory Sign (CS-DS). The main models are about 856 to 6,772 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Lit shelves, canopy lights and the directory map are a node named Glow, and the kiosk display cases a node named Glass. The fitting room curtain is its own node and slides along its rod.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Clothing-Store-and-Mall-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
