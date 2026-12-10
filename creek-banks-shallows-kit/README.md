# Creek Banks and Shallows Kit

This is a generic game art kit, not a survey or reconstruction of the original Comanche terrain or signage. Contextual water, landscaping, and trail ground are scene-only; exported GLBs are one asset each. Units are meters, with GLB +Y up and +Z forward. The models include no custom physics, motion, or collision.

In the Blender scene selector, the first scene shows the layout. Select an Edit scene to edit its original model collection; the shared collection updates its assembled instances.

## Included

- **Stepped creek bank · 2 m** (creek-bank-stepped-two-meter.glb): Faceted, damp river toe with a low terrace, cut silt face, and grass lip. Straight end profiles accept the transition and rooted bank. Meters. Waterline origin Z=0 in Blender / +Y height in GLB. Dry side is Blender +Y / glTF −Z. 2 m left to right; both end cross-sections match at mount points exactly. Foot below waterline; not a full terrain collider.
- **Recessed creek bank transition · 2 m** (creek-bank-recessed-transition-two-meter.glb): Near-shore line recesses in the middle before returning to the shared two-meter seam cross-section on either side. Meters. Waterline origin Z=0 in Blender / +Y height in GLB. Dry side is Blender +Y / glTF −Z. 2 m left to right; both end cross-sections match at mount points exactly. Foot below waterline; not a full terrain collider.
- **Root-cut creek bank · 2 m** (creek-bank-root-cut-two-meter.glb): Earth cut with exposed root forks layered into the face, and universal two-meter ends. Meters. Waterline origin Z=0 in Blender / +Y height in GLB. Dry side is Blender +Y / glTF −Z. 2 m left to right; both end cross-sections match at mount points exactly. Foot below waterline; not a full terrain collider.
- **Shallow gravel bar** (creek-shallow-gravel-bar.glb): Ovoid exposed gravel lens with a graduated spread of low water-worn cobbles. Floodwater datum z=0; the base extends below it. Scatter freeform; no interlocking edge.
- **Shallow creek driftwood snag** (creek-shallow-driftwood-snag.glb): Broken low fallen trunk dipping below the waterline; caught branches and part-buried stones. Shallow waterline datum z=0, ground below. Dressing prop, not a wall or walkable obstacle.
- **Low rock creek riffle** (creek-low-rock-riffle.glb): Nine shallow stony clasts for broken-water reaches. Rotate or offset the cluster to vary repeats without hard seams. Waterline z=0. Left/right markers at ±1.1 m are advisory alignment points, not physical joints.

## Repeatable creek edge

Keep the same orientation and move the next bank center 2.00 m along its local X. All three ends have an identical 16-point cross-section; the four alignment nodes in each piece provide the local waterline and upland datums. The landward flat reads at +0.60 m; the terrain bottoms at −0.303 m. Freeform gravel and stone clusters do not require snap alignment. Keep water as a separate game surface at the z=0 Blender datum.

## QA

Verified exported triangle counts, closed outward-facing solids, finite measured GLB bounds, and the repeatable end planes directly from exports. Sign lettering and decorative map surfaces are deliberately planar.

![Assembled props](Creek-Banks-and-Shallows-Kit-Assembled.jpg)
