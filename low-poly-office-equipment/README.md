# Low-Poly Office Equipment

Low-poly office storage and machines: a lateral file cabinet, a mobile drawer pedestal, a tall steel supply cabinet with hinged doors, a floor copier with a hinged scanner lid and touchscreen, a water cooler and a paper shredder. Real-world sizes; the main models are about 120 to 388 triangles.

Pieces: Lateral File Cabinet (OE-01), Mobile Pedestal (OE-02), Steel Storage Cabinet (OE-03), Office Copier (OE-04), Water Cooler (OE-05), Paper Shredder (OE-06).

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts, like [Low-Poly Appliances](../low-poly-small-appliances/README.md); round parts are low-segment cylinders, cones and revolves. Previews were rendered in the same Blender studio as the other low-poly furniture.

Each main GLB uses meter units, Y up, +Z forward (the front), and a bottom-center origin (wall pieces sit with their back on the wall plane). Parts are separate nodes under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code.

- **Board faces:** the whiteboards, chalkboard, cork board, flip chart pad, projector screen, the copier touchscreen and the podium's front plate are each their own node with planar 0-to-1 UVs across the face, so the game can draw on them or drop in an image or video. They are listed in `extensions.home_interiors.screens`.
- **Hinges and swivels:** locker and cabinet doors, the copier lid, the mobile whiteboard's flip, chair seats and the globe have their node origin on the hinge, pivot or axis, and the sidecar lists them in `joints` (axis, range in radians, pivot). Parts that ride along, like a door's latch or a chair's back and arms, are child nodes.
- **Wall pieces:** sidecars give a suggested mount height in `extensions.home_interiors.suggested_mount_height_m`.
- **LODs:** every model has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt without bevels and at lower segment counts; box-only pieces have little to remove, so their LODs can match.

Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Office-Equipment-all-6.jpg) or [catalog](catalog.json).
