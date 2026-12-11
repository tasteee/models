# Low-Poly Western Town

Low-poly western town pieces: saloon swinging doors, a hitching post, a wanted poster board, a wagon wheel leaning on a post, a boardwalk section, a false-front storefront, an oil lamp post, a cow skull on a fence post, a saddle on a stand, a jail cell section and a wooden water well. In this set: Saloon Swinging Doors (WT-SD), Hitching Post (WT-HP), Wanted Poster Board (WT-WB), Wagon Wheel on a Post (WT-WW), Boardwalk Section (WT-BW), False-Front Storefront (WT-FF), Oil Lamp Post (WT-OL), Cow Skull on a Fence Post (WT-CS), Saddle on a Stand (WT-SS), Jail Cell Section (WT-JC), Wooden Water Well (WT-WL). The main models are about 972 to 4,396 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the ground (floor-center origin), sized like the real thing. The front faces +Z. Glass, the lamp flame (Glow) and water are their own nodes. The saloon door leaves swing both ways on their hinges, the jail cell door swings open and the well crank turns.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Western-Town-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
