# Windows Collection

11 windows for the game's 36 × 48 in window opening in a 6 in wall. Each one fills the opening exactly (0.914 × 1.219 m) and is no deeper than the wall (0.152 m).

Meter units, +Y up, +Z out of the wall (the exterior face). Every model has two lower-detail LODs (`-lod1` about 60% of the triangles, `-lod2` about 30%). All GLBs go through the glTF-Transform optimize pass (shared meshes, welded vertices, 14-bit UVs) and need no decoder.

| Model | Finish | Hardware | Size (W × H × D) |
| --- | --- | --- | --- |
| Double-Hung Window | White | Nickel | 0.914 × 1.219 × 0.152 m |
| Colonial Six-Over-Six Window | White | Brass | 0.914 × 1.219 × 0.152 m |
| Craftsman Three-Over-One Window | Cream | Bronze | 0.914 × 1.219 × 0.152 m |
| Prairie Grid Window | Dark bronze | Bronze | 0.914 × 1.219 × 0.152 m |
| Casement Pair Window | White | Nickel | 0.914 × 1.219 × 0.152 m |
| Awning Window | White | Nickel | 0.914 × 1.219 × 0.152 m |
| Horizontal Slider Window | White | Nickel | 0.914 × 1.219 × 0.152 m |
| Picture Window | Black | Black | 0.914 × 1.219 × 0.152 m |
| Arched-Top Window | White | Brass | 0.914 × 1.219 × 0.152 m |
| Plantation Shutter Window | White | Nickel | 0.914 × 1.219 × 0.152 m |
| Steel Grid Window | Black | Black | 0.914 × 1.219 × 0.152 m |

## Fit and placement

The origin is the bottom center of the opening on the wall center plane. Place it 0.914 m (36 in) above the floor top, so its top lines up with the door head at 84 in. A window drops into any slot where the current 36 × 48 profile goes. Every pane is its own `*-glass` node on the `glass` material, so the game can hide the glass and keep the open look it has now. Moving sashes, shutters and vents are named nodes with their origin on the hinge or track (`sash-upper`, `sash-lower`, `sash-left`, `sash-right`, `sash-awning`, `sash-sliding`, `shutter-left`, `shutter-right`, `vent`). Each sidecar lists their limits under `joints`.

## Finishes

Wall-facing paint or stain is always the material `paint`; handles, hinges and locks are `hardware`. Each sidecar lists finish presets under `variants` (for example a black or bronze frame), each as a `material_overrides.paint` color, so a dark version is a recolor of the same GLB rather than a second file.

## Files

Per model: `<slug>.glb`, `<slug>-lod1.glb`, `<slug>-lod2.glb`, `<slug>.webp` and `<slug>.metadata.json` (full asset-kit record, schema v1). `catalog.json` indexes the files for the viewer. `Windows-all-11.jpg` shows every model.

## Validation

Every package passes the asset kit `validate.py` and every sidecar passes `docs/published-asset.schema.json`. Each model is also checked to stay inside its opening and the 6 in wall depth. Dimensions, bounds and triangle counts are measured from the exported GLBs. `nominal_dimensions` holds the opening size; `extensions.fit` holds the opening in ticks (1/4 in) and the placement numbers.

Built procedurally in Blender through the CLI-Anything Blender harness.
