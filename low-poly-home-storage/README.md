# Low-Poly Home Storage

Low-poly bedroom, living, dining, office and bath storage: a wardrobe, an armoire, a tall chest, a wide dresser, a media console, a sideboard, a filing cabinet, a bathroom vanity and a medicine cabinet. Real-world sizes; the main models are about 40 to 456 triangles.

Pieces: Two-Door Wardrobe (HS-01), Armoire (HS-02), Five-Drawer Tall Chest (HS-03), Nine-Drawer Dresser (HS-04), Media Console (HS-05), Sideboard (HS-06), Four-Drawer Filing Cabinet (HS-07), Bathroom Vanity (HS-08), Medicine Cabinet (HS-09).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Tables and Storage](../low-poly-tables-and-storage/README.md). Previews were rendered in the same Blender studio as the other low-poly furniture.

Each main GLB uses meter units, Y up, +Z forward, and a bottom-center origin. Wall-hung pieces (marked `wall-mounted`) have their origin at the bottom of the piece, with a suggested mount height in `extensions.home_interiors`. Every model has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt without bevels and at lower segment counts; box-only pieces have little to remove, so their LODs can match. Parts are separate nodes under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Home-Storage-all-9.jpg) or [catalog](catalog.json).
