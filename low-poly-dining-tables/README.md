# Low-Poly Dining Tables

Low-poly dining and kitchen tables: rectangular, round pedestal, farmhouse trestle, extending (leaf in), oval and sled-leg dining tables, plus square, bistro, drop-leaf and counter-height kitchen tables. Dining height 30 in, counter height 36 in. Real-world sizes; the main models are about 116 to 440 triangles.

Pieces: Rectangular Dining Table (DT-01), Round Pedestal Dining Table (DT-02), Farmhouse Trestle Table (DT-03), Extending Dining Table (DT-04), Oval Dining Table (DT-05), Sled-Leg Dining Table (DT-06), Square Kitchen Table (DT-07), Round Bistro Table (DT-08), Drop-Leaf Kitchen Table (DT-09), Counter-Height Kitchen Table (DT-10).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Kitchen](../low-poly-kitchen/README.md); soft parts (pillows, blankets, upholstery) are bevelled boxes. Previews were rendered in the same Blender studio as the other low-poly furniture.

Each main GLB uses meter units, Y up, +Z forward, and a bottom-center origin. Beds face +Z: the foot is toward +Z and the headboard toward -Z. Bedding (mattress, sheet, pillows, blanket, throw) is in its own nodes and materials so it can be recoloured or hidden, and mattress-top heights are in `extensions.home_interiors.placement_anchors_m` (`sleep_surface`, or lower and upper for the bunk bed). Tables give `top_center`. Every model has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt without bevels and at lower segment counts; box-only pieces have little to remove, so their LODs can match. Parts are separate nodes under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Dining-Tables-all-10.jpg) or [catalog](catalog.json).
