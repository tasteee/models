# Low-Poly Dance Studio

Low-poly dance studio pieces: a wall-mounted ballet barre, a freestanding double barre, a rolling studio mirror panel, a shoe cubby bench with coat hooks, a sprung dance floor panel cutaway, padded jazz cubes, a rolling sound cart with a PA speaker, a costume rack with tutus, a folding mat stack with foam rollers, a recital trophy shelf and a stage spotlight on a tripod. In this set: Wall-Mounted Ballet Barre (DS-WB), Freestanding Double Barre (DS-FB), Rolling Studio Mirror Panel (DS-MW), Shoe Cubby Bench with Coat Hooks (DS-SC), Sprung Dance Floor Panel (DS-SF), Padded Jazz Cubes (DS-CS), Rolling Sound Cart with PA Speaker (DS-SP), Costume Rack with Tutus (DS-CR), Folding Mat Stack with Foam Rollers (DS-MS), Recital Trophy Shelf (DS-TS), Stage Spotlight on Tripod (DS-SL). The main models are about 1,664 to 10,040 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. The wall barre comes with its own wall section and floor strip. The stage spotlight yoke pans about Y on the stand and the head tilts about X inside it, nested as Yoke > Head with the lit Fresnel lens Glow node inside the head. The sound cart power light is a Glow node and its phone display a Screen node.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Dance-Studio-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
