# Door Frames Collection

3 exterior door frames for the game's 38 × 84 in door opening in a 6 in wall. Each frame fills the opening exactly (0.965 × 2.134 m) and is no deeper than the wall (0.152 m), so it never grows the hole. It holds two side jambs, the head, a stop band on the exterior side, a threshold and the hinge and strike plates.

Meter units, +Y up, +Z out of the wall (the exterior face). Every model has two lower-detail LODs (`-lod1` about 60% of the triangles, `-lod2` about 30%). All GLBs go through the glTF-Transform optimize pass (shared meshes, welded vertices, 14-bit UVs) and need no decoder.

| Model | Finish | Hardware | Size (W × H × D) |
| --- | --- | --- | --- |
| Classic Door Frame | White | Brass | 0.965 × 2.134 × 0.152 m |
| Modern Door Frame | Black | Steel | 0.965 × 2.134 × 0.152 m |
| Rustic Timber Door Frame | Cedar | Black | 0.965 × 2.134 × 0.152 m |

## Fit and placement

The origin is the bottom center of the opening on the wall center plane, so place it where the hole is cut, with the floor top at y = 0. The empty node `leaf-hinge` marks where any `door-leaves` model goes; the sidecar also lists it under `attachment_points`. Collision is `none`, because the wall hole is the collider. A `clearance_volumes` box marks the inswing area.

## Finishes

Wall-facing paint or stain is always the material `paint`; handles, hinges and locks are `hardware`. Each sidecar lists finish presets under `variants` (for example a black or bronze frame), each as a `material_overrides.paint` color, so a dark version is a recolor of the same GLB rather than a second file.

## Files

Per model: `<slug>.glb`, `<slug>-lod1.glb`, `<slug>-lod2.glb`, `<slug>.webp` and `<slug>.metadata.json` (full asset-kit record, schema v1). `catalog.json` indexes the files for the viewer. `Door-Frames-all-3.jpg` shows every model.

## Validation

Every package passes the asset kit `validate.py` and every sidecar passes `docs/published-asset.schema.json`. Each model is also checked to stay inside its opening and the 6 in wall depth. Dimensions, bounds and triangle counts are measured from the exported GLBs. `nominal_dimensions` holds the opening size; `extensions.fit` holds the opening in ticks (1/4 in) and the placement numbers.

Built procedurally in Blender through the CLI-Anything Blender harness.
