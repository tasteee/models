# Low-Poly Wall Decor

Low-poly wall art and mirrors: a landscape canvas, a framed portrait print, a large square canvas, a poster on a hanger, a gallery frame trio, a round brass mirror, an arched wall mirror, a wood frame mirror and an arched floor mirror. Real-world sizes; the main models are about 24 to 284 triangles.

Pieces: Landscape Canvas (WD-01), Framed Portrait Print (WD-02), Large Square Canvas (WD-03), Poster with Hanger (WD-04), Gallery Frame Trio (WD-05), Round Brass Mirror (WD-06), Arched Wall Mirror (WD-07), Wood Frame Wall Mirror (WD-08), Arched Floor Mirror (WD-09).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Beds](../low-poly-beds/README.md). Previews were rendered in the same Blender studio as the other low-poly furniture.

Wall pieces have their origin on the wall plane at the bottom center and face +Z; `suggested_mount_height_m` is the height of that bottom edge. Every image face is its own material (`Art`, or `Art left/center/right` on the trio) with 0 to 1 front-facing UVs, so any picture can be set in code. Mirror glass is its own material (`Mirror glass · <Piece>`) to swap for a reflective one.

Each main GLB uses meter units, Y up, +Z forward. Every model has two lower-detail LODs (`-lod1`, `-lod2`). Every part is its own node under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Wall-Decor-all-9.jpg) or [catalog](catalog.json).
