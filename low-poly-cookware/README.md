# Low-Poly Cookware

Low-poly pots, pans, a kettle, a wok, bakeware and kitchen tools: stock pot, saucepan, frying pan, cast iron skillet, Dutch oven, stovetop kettle, wok, sheet pan with cookies, nested mixing bowls, colander, cutting board, knife block, utensil crock and rolling pin. Real-world sizes; the main models are about 70 to 1,490 triangles.

Pieces: Stock Pot (CK-01), Saucepan with Lid (CK-02), Frying Pan (CK-03), Cast Iron Skillet (CK-04), Dutch Oven (CK-05), Stovetop Kettle (CK-06), Wok (CK-07), Sheet Pan with Cookies (CK-08), Nested Mixing Bowls (CK-09), Colander (CK-10), Cutting Board (CK-11), Knife Block (CK-12), Utensil Crock (CK-13), Rolling Pin (CK-14).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Beds](../low-poly-beds/README.md). Previews were rendered in the same Blender studio as the other low-poly furniture.

Every piece sits on a surface with its origin at the bottom center, so it can be dropped onto a table, counter or shelf.

Lids, knobs and handles are separate parts, so a lid can be lifted off or recoloured on its own. Pans sit flat on a stovetop or counter with the origin under the center of the pot or pan, not the handle.

Each main GLB uses meter units, Y up, +Z forward. Every model has two lower-detail LODs (`-lod1`, `-lod2`). Every part is its own node under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Cookware-all-14.jpg) or [catalog](catalog.json).
