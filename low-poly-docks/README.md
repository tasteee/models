# Low-Poly Docks

Four low-poly wooden dock pieces that snap together: a straight section, a square platform with a bench, an end section with a swim ladder and a gangway ramp down to the shore. In this set: Dock Section (DK-ST), Dock Platform (DK-PL), Dock End with Swim Ladder (DK-EN), Dock Ramp (DK-RP). The main models are about 748 to 1,832 triangles, in the same low-poly style as the low-poly furniture.

Dock pieces use a span-start origin: each runs along +X from the origin, which sits at the foot of the pilings, and the deck top is 0.9 m above it. Pieces are 3 m long, and `snap-start` and `snap-end` mark the ends at the origin height; the platform adds `snap-side-left` and `snap-side-right` in the middle of its sides, turned 90 degrees. Pilings sit inside each span, so pieces join with no doubled posts. Each sidecar has a `dock_kit` extension with the deck height and its snaps.

Each main GLB uses meter units, Y up and +Z forward, and has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes and every finish is its own flat material named `<Part> · <Piece>`, so the game can recolour a piece by material name. There are no texture or paint presets.

Each model has a `<slug>.metadata.json` sidecar (schema v1) and a `<slug>.webp` preview next to its GLB. Every sidecar is tagged `low-poly` and `claude`.

See the [rendered lineup](Low-Poly-Docks-all-4.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.
