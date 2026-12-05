# Door Leaves Collection

12 exterior door leaves for the game's 38 × 84 in door opening. The leaf is its own model, separate from the frame, so it can swing. Each leaf is 36 × 81.875 × 1.75 in (0.914 × 2.080 × 0.044 m), which leaves a 1/8 in gap inside any `door-frames` model.

Meter units, +Y up, +Z out of the wall (the exterior face). Every model has two lower-detail LODs (`-lod1` about 60% of the triangles, `-lod2` about 30%). All GLBs go through the glTF-Transform optimize pass (shared meshes, welded vertices, 14-bit UVs) and need no decoder.

| Model | Finish | Hardware | Size (W × H × D) |
| --- | --- | --- | --- |
| Six-Panel Door Leaf | White | Brass | 0.922 × 2.080 × 0.149 m |
| Craftsman Door Leaf | Oak stain | Bronze | 0.922 × 2.080 × 0.149 m |
| Farmhouse Door Leaf | Sage | Black | 0.922 × 2.080 × 0.149 m |
| Modern Flush Door Leaf | Black | Steel | 0.922 × 2.080 × 0.168 m |
| Modern Slot Glass Door Leaf | Walnut stain | Black | 0.922 × 2.080 × 0.166 m |
| French Full-Lite Door Leaf | White | Nickel | 0.922 × 2.080 × 0.149 m |
| Nine-Lite Door Leaf | Navy | Nickel | 0.922 × 2.080 × 0.177 m |
| Plank Cottage Door Leaf | Barn red | Black | 0.922 × 2.080 × 0.110 m |
| Wood Screen Door Leaf | White | Black | 0.922 × 2.080 × 0.095 m |
| Arched-Lite Door Leaf | Teal | Brass | 0.922 × 2.080 × 0.149 m |
| Dutch Door Leaf | Red | Black | 0.922 × 2.080 × 0.177 m |
| Mid-Century Door Leaf | Mustard | Brass | 0.922 × 2.080 × 0.177 m |

## Fit and placement

The origin is on the hinge axis at the bottom of the leaf, on its interior face. Put the leaf on the frame node `leaf-hinge` (at [-0.4572, 0.0286, -0.0063] m from the frame origin) and it sits closed against the stop. The hinges are on the left seen from outside (-X). For a right-hand door, mirror the leaf with `scale.x = -1`. The door swings in: rotate the `leaf` node about +Y from 0 to 1.745 rad (100°). The Dutch door has two nodes, `leaf-bottom` and `leaf-top`, that swing on their own. Glass lites, the screen panel and the amber squares are separate `*-glass` child nodes, so the game can hide or swap them.

## Finishes

Wall-facing paint or stain is always the material `paint`; handles, hinges and locks are `hardware`. Each sidecar lists finish presets under `variants` (for example a black or bronze frame), each as a `material_overrides.paint` color, so a dark version is a recolor of the same GLB rather than a second file.

## Files

Per model: `<slug>.glb`, `<slug>-lod1.glb`, `<slug>-lod2.glb`, `<slug>.webp` and `<slug>.metadata.json` (full asset-kit record, schema v1). `catalog.json` indexes the files for the viewer. `Door-Leaves-all-12.jpg` shows every model.

## Validation

Every package passes the asset kit `validate.py` and every sidecar passes `docs/published-asset.schema.json`. Each model is also checked to stay inside its opening and the 6 in wall depth. Dimensions, bounds and triangle counts are measured from the exported GLBs. `nominal_dimensions` holds the opening size; `extensions.fit` holds the opening in ticks (1/4 in) and the placement numbers.

Built procedurally in Blender through the CLI-Anything Blender harness.
