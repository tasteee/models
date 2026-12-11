# Low-Poly Kitchen

Low-poly kitchen cabinets, counters and appliances: base, sink, corner and wall cabinets, a pantry, an island, a counter run, a fridge, a range and a dishwasher. Real-world sizes; the main models are about 52 to 448 triangles.

Pieces: Two-Door Base Cabinet (KC-01), Four-Drawer Base Cabinet (KC-02), Drawer-Over-Door Base Cabinet (KC-03), Sink Base Cabinet (KC-04), Corner Base Cabinet (KC-05), Kitchen Island (KC-06), Counter Run (KC-07), Two-Door Wall Cabinet (KC-08), One-Door Wall Cabinet (KC-09), Bridge Wall Cabinet (KC-10), Pantry Cabinet (KC-11), French-Door Refrigerator (KC-12), Kitchen Range (KC-13), Dishwasher (KC-14).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Tables and Storage](../low-poly-tables-and-storage/README.md). Previews were rendered in the same Blender studio as the other low-poly furniture.

Each main GLB uses meter units, Y up, +Z forward, and a bottom-center origin. Wall-hung pieces (marked `wall-mounted`) have their origin at the bottom of the piece, with a suggested mount height in `extensions.home_interiors`. Every model has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt without bevels and at lower segment counts; box-only pieces have little to remove, so their LODs can match. Parts are separate nodes under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Kitchen-all-14.jpg) or [catalog](catalog.json).
