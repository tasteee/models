# Low-Poly Bathtubs

Low-poly bathtubs: a 60 by 30 inch alcove tub, a clawfoot tub on brass feet, a freestanding oval soaker with a floor filler, a five-sided corner tub with jets, a jetted tub dropped into a tiled deck and an alcove tub with a sliding shower curtain. Each tub has a Water node at fill height. Real-world sizes; the main models are about 564 to 2,564 triangles.

Pieces: Alcove Bathtub (TB-01), Clawfoot Bathtub (TB-02), Freestanding Bathtub (TB-03), Corner Bathtub (TB-04), Drop-In Jetted Tub (TB-05), Tub with Shower Curtain (TB-06).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like the other low-poly home sets; round parts are low-segment lofts, revolves and cylinders. Previews were rendered in the same Blender studio as the other low-poly furniture.

Each main GLB uses meter units, Y up and +Z forward (the front). Floor pieces have a bottom-center origin with their back toward the wall. Wall pieces (towel bars, shower sets, the mirror) have their origin on the wall plane at the bottom of the piece and list a `suggested_mount_height_m`; the wall-hung and shelf sinks keep their origin on the wall at floor level. Parts are separate nodes under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

- **Water:** tubs, sinks and toilet bowls have a `Water` node at fill height, listed in `extensions.home_interiors.water_surfaces`; hide it for an empty basin or give it a water shader. Faucet tips and shower heads are listed in `water_spouts` with a position and direction for particles.
- **Glass:** shower doors and panels and the mirror are their own nodes (`glass_nodes`), so they can get a transparent or reflective material.
- **Moving parts:** toilet seats and lids, the hamper and bin lids and shower doors have their node origin on the hinge, and the sidecar lists them in `joints` (axis, range in radians, pivot). Shower curtains slide along their rod as prismatic joints (range in meters), with their rings as child nodes.
- **LODs:** every model has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt without bevels and at lower segment counts.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Bathtubs-all-6.jpg) or [catalog](catalog.json).
