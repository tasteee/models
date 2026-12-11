# Low-Poly Showers

Low-poly showers: a 36-inch stall with a hinged glass door, a curbless walk-in with one glass panel and a rain head, a neo-angle corner shower, a stall with a sliding curtain, two wall sets (a rain shower and a handheld on a slide bar), and fancier enclosures: bypass sliding doors, a double-wide with twin rain heads and French doors, a frameless brass shower, a curbless shower with a bench, a steam shower, a tub with a glass screen, a quadrant with curved sliding doors, a barn door on a black rail and a black grid shower. Sliding and hinged glass are their own joint nodes. Real-world sizes; the main models are about 262 to 1,786 triangles.

Pieces: Shower Stall with Glass Door (SH-01), Walk-In Glass Shower (SH-02), Neo-Angle Corner Shower (SH-03), Shower Stall with Curtain (SH-04), Rain Shower Set (SH-05), Handheld Shower and Slide Bar (SH-06), Bypass Sliding Door Shower (SH-07), Double-Wide Shower (SH-08), Frameless Shower with Brass (SH-09), Curbless Shower with Bench (SH-10), Steam Shower (SH-11), Tub with Glass Screen (SH-12), Quadrant Corner Shower (SH-13), Barn Door Shower (SH-14), Black Grid Shower (SH-15).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like the other low-poly home sets; round parts are low-segment lofts, revolves and cylinders. Previews were rendered in the same Blender studio as the other low-poly furniture.

Each main GLB uses meter units, Y up and +Z forward (the front). Floor pieces have a bottom-center origin with their back toward the wall. Wall pieces (towel bars, shower sets, the mirror) have their origin on the wall plane at the bottom of the piece and list a `suggested_mount_height_m`; the wall-hung and shelf sinks keep their origin on the wall at floor level. Parts are separate nodes under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

- **Water:** tubs, sinks and toilet bowls have a `Water` node at fill height, listed in `extensions.home_interiors.water_surfaces`; hide it for an empty basin or give it a water shader. Faucet tips and shower heads are listed in `water_spouts` with a position and direction for particles.
- **Glass:** shower doors and panels and the mirror are their own nodes (`glass_nodes`), so they can get a transparent or reflective material.
- **Moving parts:** toilet seats and lids, the hamper and bin lids and shower doors have their node origin on the hinge, and the sidecar lists them in `joints` (axis, range in radians, pivot). Shower curtains slide along their rod as prismatic joints (range in meters), with their rings as child nodes.
- **LODs:** every model has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt without bevels and at lower segment counts.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Showers-all-15.jpg) or [catalog](catalog.json).
