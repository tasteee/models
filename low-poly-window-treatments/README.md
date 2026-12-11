# Low-Poly Window Treatments

Low-poly curtains and blinds sized for the standard 36x48 in window with a 36 in sill: linen and blackout curtain pairs, a sheer panel, a cafe curtain, a roller shade and venetian blinds. Real-world sizes; the main models are about 148 to 664 triangles.

Pieces: Linen Curtain Pair (WT-01), Blackout Curtain Pair (WT-02), Sheer Curtain Panel (WT-03), Cafe Curtain (WT-04), Roller Shade (WT-05), Venetian Blinds (WT-06).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Beds](../low-poly-beds/README.md). Previews were rendered in the same Blender studio as the other low-poly furniture.

Curtains hang from a rod 2.3 m up; their origin is on the floor at the wall plane. The cafe curtain, roller shade and blinds mount inside the window; their origin is the window sill (`suggested_mount_height_m` 0.914). The sheer is semi-transparent and double-sided.

Each main GLB uses meter units, Y up, +Z forward. Every model has two lower-detail LODs (`-lod1`, `-lod2`). Every part is its own node under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Window-Treatments-all-6.jpg) or [catalog](catalog.json).
