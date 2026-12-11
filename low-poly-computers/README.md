# Low-Poly Computers

Low-poly computer setup: a 24-inch monitor, a 34-inch ultrawide, an open laptop with a hinged lid, a gaming desktop tower, a keyboard, a mouse, an inkjet printer with a hinged scanner lid and a Wi-Fi router. The desk lamp lives with the lighting sets. Real-world sizes; the main models are about 104 to 520 triangles.

Pieces: 24-Inch Monitor (PC-01), 34-Inch Ultrawide Monitor (PC-02), Laptop (PC-03), Desktop Tower (PC-04), Keyboard (PC-05), Computer Mouse (PC-06), Printer (PC-07), Wi-Fi Router (PC-08).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Kitchen](../low-poly-kitchen/README.md); round parts are low-segment cylinders, cones and revolves. Previews were rendered in the same Blender studio as the other low-poly furniture.

Each main GLB uses meter units, Y up, +Z forward (the front), and a bottom-center origin (the ceiling fan's origin is at the ceiling). Parts are separate nodes under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

- **Screens:** every TV, monitor, laptop and display screen is its own node with a material named `Screen · <Piece>` (or `Display · <Piece>`) and planar 0-to-1 UVs across its face, so the game can drop in an image, a video texture or an emissive glow. They are listed in `extensions.home_interiors.screens`.
- **Hinges and spinning parts:** doors, lids, the laptop lid, the mixer head and fan blades have their node origin on the hinge or hub, and the sidecar lists them in `joints` (axis, range in radians, pivot). Parts that ride along, like a door's glass and handle, are child nodes.
- **LODs:** every model has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt without bevels and at lower segment counts; box-only pieces have little to remove, so their LODs can match.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Computers-all-8.jpg) or [catalog](catalog.json).
