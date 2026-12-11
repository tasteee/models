# Low-Poly Store Shelving

Low-poly store fixtures: an empty 4-foot gondola wall shelf, a stocked double-sided gondola island, an end cap, chrome wire shelving, a two-door glass cooler with hinged doors, an open produce cooler, bulk bins, a display chest freezer and a bakery case. These are store fixtures, built bigger and plainer than the home shelving in Low-Poly Shelving. Real-world sizes; the main models are about 220 to 11,384 triangles.

Pieces: Gondola Wall Shelf (SS-01), Stocked Gondola Island (SS-02), Gondola End Cap (SS-03), Wire Shelving (SS-04), Glass Door Cooler (SS-05), Open Produce Cooler (SS-06), Bulk Bins (SS-07), Display Chest Freezer (SS-08), Bakery Display Case (SS-09).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Kitchen](../low-poly-kitchen/README.md); round parts are low-segment cylinders, spheres, cones and revolves. Previews were rendered in the same Blender studio as the other low-poly sets.

Each main GLB uses meter units, Y up, +Z forward (the front) and a bottom-center origin. Wall pieces (blade sign, storefront sign, door sign, awning) have their back on the wall plane at the origin and reach out along +Z; the sidecar gives a suggested mount height. Parts are separate nodes under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

- **Sign faces:** every sign, header, valance or logo panel meant for text or a picture is its own node named `Sign face` (and `Sign face back` on two-sided signs), with a material `Sign face · <Piece>` and planar 0-to-1 UVs across its face. Drop in a texture or a canvas with the shop's name or prices. They are listed in `extensions.market_shop.sign_faces`. Register and terminal screens are listed under `screens` the same way.
- **Goods:** produce, bottles, cans and boxes are their own nodes (`Apples`, `Cans`, `Boxed goods`...), so a game can hide them for an empty shelf or swap their colours.
- **Hinges:** the glass cooler's doors have their node origin on the hinge, with glass and handle as child nodes, and the sidecar lists them in `joints` (axis, range in radians, pivot).
- **Glass:** glass and clear plastic use a material with alpha, so they need a transparent pass.
- **LODs:** every model has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt without bevels and at lower segment counts; box-only pieces have little to remove, so their LODs can match.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Store-Shelving-all-9.jpg) or [catalog](catalog.json).
