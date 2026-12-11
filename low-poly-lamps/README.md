# Low-Poly Lamps

Low-poly floor, table and desk lamps: tripod, arc, torchiere and paper column floor lamps; a ceramic gourd and a mushroom table lamp; a banker's lamp and an articulated desk lamp. Real-world sizes; the main models are about 112 to 792 triangles.

Pieces: Tripod Floor Lamp (LA-01), Arc Floor Lamp (LA-02), Torchiere Floor Lamp (LA-03), Paper Column Floor Lamp (LA-04), Ceramic Gourd Table Lamp (LA-05), Banker's Desk Lamp (LA-06), Articulated Desk Lamp (LA-07), Mushroom Table Lamp (LA-08).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Beds](../low-poly-beds/README.md). Previews were rendered in the same Blender studio as the other low-poly furniture.

Shades and bulbs are separate parts. Each bulb is a small emissive mesh (material `Bulb · <Piece>`), and each sidecar lists a `lights` entry (point light at the bulb, lumens, 2700 K) the game can turn into a real light.

Each main GLB uses meter units, Y up, +Z forward. Every model has two lower-detail LODs (`-lod1`, `-lod2`). Every part is its own node under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Lamps-all-8.jpg) or [catalog](catalog.json).
