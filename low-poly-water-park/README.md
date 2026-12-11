# Low-Poly Water Park

Low-poly water park pieces: a spiral tube slide tower, an open body slide, a splash pad, a tipping bucket play tower, a mushroom umbrella fountain, a two-person river tube, a wave pool edge section, a water cannon, a kiddie frog slide, a towel rental hut and a pool rules sign. In this set: Spiral Tube Slide Tower (WP-TS), Open Body Slide (WP-BS), Splash Pad (WP-SP), Tipping Bucket Play Tower (WP-TB), Mushroom Umbrella Fountain (WP-MU), Two-Person River Tube (WP-LR), Wave Pool Edge Section (WP-WE), Water Cannon (WP-WC), Kiddie Frog Slide (WP-FS), Towel Rental Hut (WP-TH), Pool Rules Sign (WP-RS). The main models are about 1,208 to 10,428 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the ground (floor-center origin), sized like the real thing. The front faces +Z. Water, jets and the fountain curtain are their own Water node. The giant bucket tips on its axle and the water cannon barrel swivels on its post.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Water-Park-all-11.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
