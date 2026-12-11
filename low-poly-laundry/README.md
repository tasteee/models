# Low-Poly Laundry

Low-poly laundry room: 27-inch front-load washer and dryer with hinged round doors, a stacked graphite pair, a top-load washer with a hinged lid, a laundry basket with towels and an ironing board with an iron. Real-world sizes; the main models are about 216 to 740 triangles.

Pieces: Front-Load Washer (LD-01), Front-Load Dryer (LD-02), Stacked Washer and Dryer (LD-03), Top-Load Washer (LD-04), Laundry Basket (LD-05), Ironing Board (LD-06).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Kitchen](../low-poly-kitchen/README.md); round parts are low-segment cylinders, cones and revolves. Previews were rendered in the same Blender studio as the other low-poly furniture.

Each main GLB uses meter units, Y up, +Z forward (the front), and a bottom-center origin (the ceiling fan's origin is at the ceiling). Parts are separate nodes under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

- **Screens:** every TV, monitor, laptop and display screen is its own node with a material named `Screen · <Piece>` (or `Display · <Piece>`) and planar 0-to-1 UVs across its face, so the game can drop in an image, a video texture or an emissive glow. They are listed in `extensions.home_interiors.screens`.
- **Hinges and spinning parts:** doors, lids, the laptop lid, the mixer head and fan blades have their node origin on the hinge or hub, and the sidecar lists them in `joints` (axis, range in radians, pivot). Parts that ride along, like a door's glass and handle, are child nodes.
- **LODs:** every model has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt without bevels and at lower segment counts; box-only pieces have little to remove, so their LODs can match.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Laundry-all-6.jpg) or [catalog](catalog.json).
