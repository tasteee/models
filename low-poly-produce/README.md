# Low-Poly Produce

Low-poly fruit for counters, tables and market stalls: apple, pear, orange, lemon, banana bunch, grape bunch, pineapple, whole and halved watermelon, a fruit bowl and a crate of apples. Real-world sizes; the main models are about 212 to 5,840 triangles.

Pieces: Apple (PR-01), Pear (PR-02), Orange (PR-03), Lemon (PR-04), Banana Bunch (PR-05), Grape Bunch (PR-06), Pineapple (PR-07), Watermelon (PR-08), Watermelon Half (PR-09), Fruit Bowl (PR-10), Apple Crate (PR-11).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Beds](../low-poly-beds/README.md). Previews were rendered in the same Blender studio as the other low-poly furniture.

Every piece sits on a surface with its origin at the bottom center, so it can be dropped onto a table, counter or shelf.

Skins, stems and leaves are separate parts. The fruit bowl and apple crate reuse the same fruit shapes, with each fruit kind as its own part.

Each main GLB uses meter units, Y up, +Z forward. Every model has two lower-detail LODs (`-lod1`, `-lod2`). Every part is its own node under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Produce-all-11.jpg) or [catalog](catalog.json).
