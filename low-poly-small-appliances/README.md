# Low-Poly Small Appliances

Low-poly countertop appliances: a microwave with a hinged door, a toaster, a toaster oven with a drop-down door, an electric kettle, a drip coffee maker, an espresso machine, a blender, a tilt-head stand mixer and an air fryer. They sit on a counter: the origin is the bottom of the feet. Real-world sizes; the main models are about 132 to 596 triangles.

Pieces: Microwave (SA-01), Toaster (SA-02), Toaster Oven (SA-03), Electric Kettle (SA-04), Drip Coffee Maker (SA-05), Espresso Machine (SA-06), Blender (SA-07), Stand Mixer (SA-08), Air Fryer (SA-09).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Kitchen](../low-poly-kitchen/README.md); round parts are low-segment cylinders, cones and revolves. Previews were rendered in the same Blender studio as the other low-poly furniture.

Each main GLB uses meter units, Y up, +Z forward (the front), and a bottom-center origin (the ceiling fan's origin is at the ceiling). Parts are separate nodes under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

- **Screens:** every TV, monitor, laptop and display screen is its own node with a material named `Screen · <Piece>` (or `Display · <Piece>`) and planar 0-to-1 UVs across its face, so the game can drop in an image, a video texture or an emissive glow. They are listed in `extensions.home_interiors.screens`.
- **Hinges and spinning parts:** doors, lids, the laptop lid, the mixer head and fan blades have their node origin on the hinge or hub, and the sidecar lists them in `joints` (axis, range in radians, pivot). Parts that ride along, like a door's glass and handle, are child nodes.
- **LODs:** every model has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt without bevels and at lower segment counts; box-only pieces have little to remove, so their LODs can match.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Small-Appliances-all-9.jpg) or [catalog](catalog.json).
