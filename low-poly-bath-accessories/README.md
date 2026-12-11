# Low-Poly Bath Accessories

Low-poly bath accessories: a towel bar, a towel ring, a toilet paper holder and stand, a towel shelf, a bath mat, a wicker hamper, a digital scale, a lighted vanity mirror, a soap and toothbrush set, a toilet brush, a pedal bin, a leaning towel ladder and a bathtub caddy. Real-world sizes; the main models are about 156 to 734 triangles.

Pieces: Towel Bar (BA-01), Towel Ring (BA-02), Toilet Paper Holder (BA-03), Toilet Paper Stand (BA-04), Towel Shelf (BA-05), Bath Mat (BA-06), Laundry Hamper (BA-07), Bathroom Scale (BA-08), Lighted Vanity Mirror (BA-09), Soap and Toothbrush Set (BA-10), Toilet Brush Holder (BA-11), Pedal Bin (BA-12), Towel Ladder (BA-13), Bathtub Caddy (BA-14).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like the other low-poly home sets; round parts are low-segment lofts, revolves and cylinders. Previews were rendered in the same Blender studio as the other low-poly furniture.

Each main GLB uses meter units, Y up and +Z forward (the front). Floor pieces have a bottom-center origin with their back toward the wall. Wall pieces (towel bars, shower sets, the mirror) have their origin on the wall plane at the bottom of the piece and list a `suggested_mount_height_m`; the wall-hung and shelf sinks keep their origin on the wall at floor level. Parts are separate nodes under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

- **Water:** tubs, sinks and toilet bowls have a `Water` node at fill height, listed in `extensions.home_interiors.water_surfaces`; hide it for an empty basin or give it a water shader. Faucet tips and shower heads are listed in `water_spouts` with a position and direction for particles.
- **Glass:** shower doors and panels and the mirror are their own nodes (`glass_nodes`), so they can get a transparent or reflective material.
- **Moving parts:** toilet seats and lids, the hamper and bin lids and shower doors have their node origin on the hinge, and the sidecar lists them in `joints` (axis, range in radians, pivot). Shower curtains slide along their rod as prismatic joints (range in meters), with their rings as child nodes.
- **LODs:** every model has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt without bevels and at lower segment counts.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Bath-Accessories-all-14.jpg) or [catalog](catalog.json).
