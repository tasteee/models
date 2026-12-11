# Low-Poly Dinnerware

Low-poly plates, bowls, cups, glasses, a pitcher, a teapot and cutlery, plus a ready-made place setting and a dinner set for four to dress a dining table in one drop. Real-world sizes; the main models are about 196 to 5,952 triangles.

Pieces: Dinner Plate (DW-01), Side Plate (DW-02), Soup Bowl (DW-03), Serving Bowl (DW-04), Coffee Mug (DW-05), Teacup and Saucer (DW-06), Drinking Glass (DW-07), Wine Glass (DW-08), Water Pitcher (DW-09), Teapot (DW-10), Cutlery Set (DW-11), Place Setting (DW-12), Dinner Set for Four (DW-13).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Beds](../low-poly-beds/README.md). Previews were rendered in the same Blender studio as the other low-poly furniture.

Every piece sits on a surface with its origin at the bottom center, so it can be dropped onto a table, counter or shelf.

Drinks (coffee, tea, water, wine) are their own parts and materials, so they can be hidden for empty cups. Glass and water use see-through materials (alpha). The dinner set for four has its origin at the middle of the tabletop and fits a table about 1.4 x 0.85 m.

Each main GLB uses meter units, Y up, +Z forward. Every model has two lower-detail LODs (`-lod1`, `-lod2`). Every part is its own node under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Dinnerware-all-13.jpg) or [catalog](catalog.json).
