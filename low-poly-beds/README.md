# Low-Poly Beds

Low-poly made-up beds from twin to king: platform beds in all four sizes, panel beds, upholstered channel-tufted beds, a spindle bed, a metal bed, a four-poster and a daybed. Mattresses use standard US sizes (twin 38x75 in, full 54x75, queen 60x80, king 76x80). Real-world sizes; the main models are about 184 to 1,732 triangles.

Pieces: Twin Platform Bed (BD-01), Full Platform Bed (BD-02), Queen Platform Bed (BD-03), King Platform Bed (BD-04), Full Panel Bed (BD-05), Queen Panel Bed (BD-06), Queen Upholstered Bed (BD-07), King Upholstered Bed (BD-08), Twin Spindle Bed (BD-09), Full Metal Bed (BD-10), Queen Four-Poster Bed (BD-11), Twin Daybed (BD-12).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Kitchen](../low-poly-kitchen/README.md); soft parts (pillows, blankets, upholstery) are bevelled boxes. Previews were rendered in the same Blender studio as the other low-poly furniture.

Each main GLB uses meter units, Y up, +Z forward, and a bottom-center origin. Beds face +Z: the foot is toward +Z and the headboard toward -Z. Bedding (mattress, sheet, pillows, blanket, throw) is in its own nodes and materials so it can be recoloured or hidden, and mattress-top heights are in `extensions.home_interiors.placement_anchors_m` (`sleep_surface`, or lower and upper for the bunk bed). Tables give `top_center`. Every model has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt without bevels and at lower segment counts; box-only pieces have little to remove, so their LODs can match. Parts are separate nodes under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Beds-all-12.jpg) or [catalog](catalog.json).
