# Low-Poly Kids Beds

Low-poly kids' beds: a twin-over-twin bunk bed, a twin loft bed with a desk underneath, a slatted crib and a toddler bed, all made up. Crib and toddler bed take a standard 28x52 in crib mattress. Real-world sizes; the main models are about 304 to 780 triangles.

Pieces: Twin Bunk Bed (KB-01), Twin Loft Bed with Desk (KB-02), Crib (KB-03), Toddler Bed (KB-04).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Kitchen](../low-poly-kitchen/README.md); soft parts (pillows, blankets, upholstery) are bevelled boxes. Previews were rendered in the same Blender studio as the other low-poly furniture.

Each main GLB uses meter units, Y up, +Z forward, and a bottom-center origin. Beds face +Z: the foot is toward +Z and the headboard toward -Z. Bedding (mattress, sheet, pillows, blanket, throw) is in its own nodes and materials so it can be recoloured or hidden, and mattress-top heights are in `extensions.home_interiors.placement_anchors_m` (`sleep_surface`, or lower and upper for the bunk bed). Tables give `top_center`. Every model has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt without bevels and at lower segment counts; box-only pieces have little to remove, so their LODs can match. Parts are separate nodes under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Kids-Beds-all-4.jpg) or [catalog](catalog.json).
