# Low-Poly Rugs

Low-poly rugs at real sizes: a 5x8 bordered rug, an 8x10 striped rug, a 6 ft round rug, a 2.5x8 kilim runner and a braided oval rug, all 12 mm thick. Real-world sizes; the main models are about 96 to 1,004 triangles.

Pieces: Bordered Area Rug 5x8 (RG-01), Striped Area Rug 8x10 (RG-02), Round Area Rug 6ft (RG-03), Kilim Runner 2.5x8 (RG-04), Braided Oval Rug (RG-05).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Beds](../low-poly-beds/README.md). Previews were rendered in the same Blender studio as the other low-poly furniture.

Pattern parts are raised 2 mm so they never flicker against the field. The `Field · <Piece>` material has 0 to 1 top-down UVs, so a rug image can be set on it in code.

Each main GLB uses meter units, Y up, +Z forward. Every model has two lower-detail LODs (`-lod1`, `-lod2`). Every part is its own node under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Rugs-all-5.jpg) or [catalog](catalog.json).
