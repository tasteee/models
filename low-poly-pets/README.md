# Low-Poly Pets

Low-poly pet pieces: a dog bed, a wire crate, a dog house, a cat tree, a litter box, bowls on a mat, a fish tank on a stand, a bird cage, a hamster cage and a carrier. In this set: Round Dog Bed (PT-DB), Wire Dog Crate (PT-DC), Dog House (PT-DH), Cat Tree (PT-CT), Covered Litter Box (PT-LB), Pet Bowls on Mat (PT-BW), Fish Tank on Stand (PT-FT), Bird Cage on Stand (PT-BC), Hamster Cage (PT-HC), Pet Carrier (PT-PC). The main models are about 240 to 2,114 triangles, in the same low-poly style as the other low-poly sets.

Each model is centered on X and Z and sits on the floor (floor-center origin), sized like the real thing. The front faces +Z. Glass, water and the tank light are their own nodes. Crate and carrier doors swing on their hinges, the litter box hood lifts, and the hamster wheel spins.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Pets-all-10.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
