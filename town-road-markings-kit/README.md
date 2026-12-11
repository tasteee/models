# Road Markings Kit

Generic period-friendly neighborhood game art. Nothing here asserts historical condition, position, or appearance of any particular Comanche home. The backdrop asphalt and curbs live in the Blender scene only. Standalone GLBs use meters, +Y up, and +Z forward. No gameplay physics or active effects are supplied.

In Blender, the first scene shows the layout. Pick an Edit scene from the scene selector to edit a specific original model collection; edits are reflected in the assembled instances.

## Included

- **Zebra crosswalk overlay · 24 ft** (road-crosswalk-zebra-24ft.glb): Nine worn off-white crosswalk stripes spanning exactly 24 ft across both lanes. No road or curb mesh included. Center on the 24 ft road, +Z along the road rather than across it. Bounds 24 ft X × 8 ft depth.
- **Single-lane stop bar · 12 ft** (road-stop-bar-12ft.glb): Solid late-2000s-style aged off-white town road marking; exact 12 ft authored lane span. Align X across one 12 ft lane; authored stripe depth 18 in.
- **Straight roadway lane arrow** (road-straight-arrow-single-lane.glb): Municipal-style straight directional paint silhouette. Distinct from the drive-thru and parking catalog art. Origin on intended road plane. GLB +Z goes lane-forward, +Y goes up. Add a small positive offset above the receiver.
- **Left-turn roadway lane arrow** (road-left-turn-arrow-single-lane.glb): Single connected curve-and-head paint silhouette for a single left-turn lane. Origin on intended road plane. GLB +Z goes lane-forward, +Y goes up. Add a small positive offset above the receiver.
- **Double solid ochre centerline · 12 ft** (road-double-yellow-solid-12ft.glb): Two solid center stripes with exact 12 ft repeated end profile and crosswise-only feather. Repeat center every 12 ft along local Z in GLB, or use end markers.
- **Single yellow skip marking · 20 ft repeat** (road-yellow-skip-centerline-20ft.glb): One isolated worn ochre dash, 8 ft painted in a 20 ft art repeat with a measured gap. Follow the 20 ft marker-to-marker repeat along GLB Z; paint itself spans 8 ft.

## Placement

Blender +Z points up, the lane runs toward −Y; GLB +Y points up and +Z is lane-forward. Center the overlays over a locally flat road receiver, and let the scene use a small render offset above it (e.g. +0.002 m for the flat proof). These are up-facing single-sided relief decals with no collision or backside triangles. The minor relief on the outline is less than 3 mm and solely for clear rendering. For a sloped/crowned surface, align the material geometry to its local road surface instead of hovering a flat overlay above it.

The crosswalk has an exact 24 ft decoration width and 8 ft along-lane depth. The stop bar spans one 12 ft lane. For double center stripes use 12 ft repeated centers. The broken single stripe has an 8 ft painted dash in a 20 ft spacing. Place with the included anchors, not by scaling GLBs to space. These road paint meshes do not republish the independent parking and drive-through markings.
Designated named materials support per-instance color overrides in a compatible app. Defaults are visible in the exported GLB; the art pack does not add a game or viewer color picker.

## QA

Checked real bounds, triangle counts, outward-facing 3D parts, named placement anchors, and visual contact at the assembled joins. Exports contain only deliberately open upward-facing marking/patch surfaces. No overlay exceeds the 3 mm total zone.

![Assembled props](Road-Markings-Kit-Assembled.jpg)
