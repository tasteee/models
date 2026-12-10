# Low-Poly Tables and Storage

Low-poly case goods and tables: Shelf Coffee Table (TS-01), Pedestal Side Table (TS-02), Two-Drawer Nightstand (TS-03), Open Bookcase (TS-04), Writing Desk (TS-05), Six-Drawer Dresser (TS-06). Real-world sizes. Every piece is closed and joined: legs meet the frame, drawer fronts sit on the case and pulls sit on the drawers. The main models are about 120 to 496 triangles.

These were built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`), a small headless modeler, as a trial against the Blender pipeline used for the other low-poly furniture. Previews were rendered in the same Blender studio as the other sets.

Each main GLB uses meter units, Y up, +Z forward, and a floor-center origin. Every model has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt without bevels and at lower segment counts. Box-only pieces have little left to remove, so their two LODs can match. Parts are separate nodes under one root, and each finish is its own named material (`<Part> · <Piece>`) so it can be recoloured.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview, with a top-center placement anchor (and shelf centers on the bookcase). Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Tables-and-Storage-all-6.jpg) or [catalog](catalog.json).
