# Low-Poly Shelving

Low-poly shelving: cube organizers with fabric bins, bookcases, wall shelves, a shoe rack bench and metal utility shelving. Real-world sizes; the main models are about 36 to 256 triangles.

Pieces: Nine-Cube Shelf (SH-01), Eight-Cube Shelf (SH-02), Bookcase Cabinet (SH-03), Low Bookshelf (SH-04), Bracket Wall Shelf (SH-05), Floating Shelf Trio (SH-06), Shoe Rack Bench (SH-07), Utility Shelving (SH-08).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Tables and Storage](../low-poly-tables-and-storage/README.md). Previews were rendered in the same Blender studio as the other low-poly furniture.

Each main GLB uses meter units, Y up, +Z forward, and a bottom-center origin. Wall-hung pieces (marked `wall-mounted`) have their origin at the bottom of the piece, with a suggested mount height in `extensions.home_interiors`. Every model has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt without bevels and at lower segment counts; box-only pieces have little to remove, so their LODs can match. Parts are separate nodes under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Shelving-all-8.jpg) or [catalog](catalog.json).
