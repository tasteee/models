# Road Wear Kit

Generic period-friendly neighborhood game art. Nothing here asserts historical condition, position, or appearance of any particular Comanche home. The backdrop asphalt and curbs live in the Blender scene only. Standalone GLBs use meters, +Y up, and +Z forward. No gameplay physics or active effects are supplied.

In Blender, the first scene shows the layout. Pick an Edit scene from the scene selector to edit a specific original model collection; edits are reflected in the assembled instances.

## Included

- **Utility cut asphalt overlay · 5 × 8 ft** (road-utility-cut-overlay.glb): Rectangular discolored patch with thin cut seam and subdued scattered aggregate, 5 ft × 8 ft. Origin on intended road plane. GLB +Z goes lane-forward, +Y goes up. Add a small positive offset above the receiver.
- **Irregular asphalt repair patch** (road-irregular-asphalt-repair-patch.glb): Feathered hand-laid-looking charcoal repair area with mottled edge and aggregate, no modeled cavity or curb cut. Origin on intended road plane. GLB +Z goes lane-forward, +Y goes up. Add a small positive offset above the receiver.
- **Repeatable trench repair strip · 12 ft** (road-trench-repair-strip-12ft.glb): Narrow leveled trench repair texture in geometry. Repeat-ready 12 ft bay with undisturbed matching end profiles. Repeat along GLB Z with exact 12 ft center spacing or the supplied anchor pair.
- **Branching asphalt fatigue crack** (road-branching-asphalt-crack.glb): Thin multibranch unsealed fatigue crack silhouette; no damage data or model displaced underneath. Origin on intended road plane. GLB +Z goes lane-forward, +Y goes up. Add a small positive offset above the receiver.
- **Sealed road crack web** (road-sealed-web-crack-overlay.glb): Closed outer tar-seal silhouette and joined inner lattice branches for softly weathered paving. Origin on intended road plane. GLB +Z goes lane-forward, +Y goes up. Add a small positive offset above the receiver.
- **Gravel at worn road edge** (road-gravel-worn-edge-overlay.glb): Density-tapered scattered flat gravel clast paint for breaking up the road-to-shoulder transition. Orient GLB +Z along road travel; local X negative is the gritty shoulder side. Align by the edge guide node.

## Placement

Blender +Z points up, the lane runs toward −Y; GLB +Y points up and +Z is lane-forward. Center the overlays over a locally flat road receiver, and let the scene use a small render offset above it (e.g. +0.002 m for the flat proof). These are up-facing single-sided relief decals with no collision or backside triangles. The minor relief on the outline is less than 3 mm and solely for clear rendering. For a sloped/crowned surface, align the material geometry to its local road surface instead of hovering a flat overlay above it.

The utility patch footprint is exactly 5 × 8 ft. The long trench patch repeats at 12 ft using matching anchor-to-anchor profiles. Individual cracks, gravel, and small patch art can be placed freeform; no geometry is removed from the base road.
Designated named materials support per-instance color overrides in a compatible app. Defaults are visible in the exported GLB; the art pack does not add a game or viewer color picker.

## QA

Checked real bounds, triangle counts, outward-facing 3D parts, named placement anchors, and visual contact at the assembled joins. Exports contain only deliberately open upward-facing marking/patch surfaces. No overlay exceeds the 3 mm total zone.

![Assembled props](Road-Wear-Kit-Assembled.jpg)
