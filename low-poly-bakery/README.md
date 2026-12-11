# Low-Poly Bakery

Low-poly breads and treats: a sandwich loaf, a baguette, a sourdough boule, a layer cake on a stand, a fruit pie, a pepperoni pizza on a board and a cupcake. Real-world sizes; the main models are about 80 to 2,376 triangles.

Pieces: Bread Loaf (BK-01), Baguette (BK-02), Sourdough Boule (BK-03), Layer Cake on Stand (BK-04), Fruit Pie (BK-05), Pizza on Board (BK-06), Cupcake (BK-07).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Beds](../low-poly-beds/README.md). Previews were rendered in the same Blender studio as the other low-poly furniture.

Every piece sits on a surface with its origin at the bottom center, so it can be dropped onto a table, counter or shelf.

Toppings, frosting, scores and stands are separate parts, so they can be recoloured or hidden (for example a plain cheese pizza).

Each main GLB uses meter units, Y up, +Z forward. Every model has two lower-detail LODs (`-lod1`, `-lod2`). Every part is its own node under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Bakery-all-7.jpg) or [catalog](catalog.json).
