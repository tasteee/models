# Low-Poly Pantry

Low-poly groceries and pantry goods: cereal box, milk carton, egg carton, pantry jar trio, wine bottle, olive oil bottle, cheese wheel with a wedge, salt and pepper shakers and a stack of canned goods. Real-world sizes; the main models are about 36 to 1,344 triangles.

Pieces: Cereal Box (PN-01), Milk Carton (PN-02), Egg Carton (PN-03), Pantry Jar Trio (PN-04), Wine Bottle (PN-05), Olive Oil Bottle (PN-06), Cheese Wheel and Wedge (PN-07), Salt and Pepper Shakers (PN-08), Canned Goods Stack (PN-09).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Beds](../low-poly-beds/README.md). Previews were rendered in the same Blender studio as the other low-poly furniture.

Every piece sits on a surface with its origin at the bottom center, so it can be dropped onto a table, counter or shelf.

The cereal box and milk carton have a `Front label` material with 0 to 1 front-facing UVs, so any package art can be set in code. Jar fillings and can labels are separate parts.

Each main GLB uses meter units, Y up, +Z forward. Every model has two lower-detail LODs (`-lod1`, `-lod2`). Every part is its own node under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Pantry-all-9.jpg) or [catalog](catalog.json).
