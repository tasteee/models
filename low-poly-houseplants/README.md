# Low-Poly Houseplants

Low-poly potted houseplants: snake plant, monstera on a plant stand, fiddle-leaf fig in a basket, trailing pothos, a succulent trio on a tray, peace lily and kentia palm. Real-world sizes; the main models are about 1,010 to 4,526 triangles.

Pieces: Snake Plant (HP-01), Monstera (HP-02), Fiddle-Leaf Fig (HP-03), Trailing Pothos (HP-04), Succulent Trio (HP-05), Peace Lily (HP-06), Kentia Palm (HP-07).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Beds](../low-poly-beds/README.md). Previews were rendered in the same Blender studio as the other low-poly furniture.

Pots, soil, stems and leaves are separate parts. LODs keep the pot and drop about a third, then half, of the leaves.

Each main GLB uses meter units, Y up, +Z forward. Every model has two lower-detail LODs (`-lod1`, `-lod2`). Every part is its own node under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Houseplants-all-7.jpg) or [catalog](catalog.json).
