# Low-Poly Light Fixtures

Low-poly ceiling and wall lights: dome, globe-trio and drum pendants, a flush mount, a six-arm chandelier, a swing-arm sconce and an up-down cylinder sconce. Real-world sizes; the main models are about 372 to 2,062 triangles.

Pieces: Dome Pendant Light (LF-01), Globe Pendant Trio (LF-02), Drum Pendant Light (LF-03), Flush Mount Ceiling Light (LF-04), Six-Arm Chandelier (LF-05), Swing-Arm Wall Sconce (LF-06), Cylinder Up-Down Sconce (LF-07).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Beds](../low-poly-beds/README.md). Previews were rendered in the same Blender studio as the other low-poly furniture.

Ceiling pieces have their origin on the ceiling plane and hang down (-Y). Sconces have their origin on the wall plane at the bottom of the fixture, facing +Z, with `suggested_mount_height_m` in `extensions.home_interiors`. Shades and bulbs are separate parts; bulbs are emissive and every sidecar has a `lights` entry at each bulb.

Each main GLB uses meter units, Y up, +Z forward. Every model has two lower-detail LODs (`-lod1`, `-lod2`). Every part is its own node under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Light-Fixtures-all-7.jpg) or [catalog](catalog.json).
