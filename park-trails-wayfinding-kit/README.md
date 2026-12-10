# Park Trails and Wayfinding Kit

This is a generic game art kit, not a survey or reconstruction of the original Comanche terrain or signage. Contextual water, landscaping, and trail ground are scene-only; exported GLBs are one asset each. Units are meters, with GLB +Y up and +Z forward. The models include no custom physics, motion, or collision.

In the Blender scene selector, the first scene shows the layout. Select an Edit scene to edit its original model collection; the shared collection updates its assembled instances.

## Included

- **Timber trail map kiosk** (trail-timber-map-kiosk.glb): Two-post trailhead kiosk with generic map graphics and shallow weather canopy. The illustrative map is not a depiction of Comanche. Meters; base is world floor datum. Blender -Y / glTF +Z is forward.
- **Upright trail blaze marker** (trail-upright-blaze-marker.glb): Low timber direction marker with a painted trail symbol and fastening details. Meters; base is world floor datum. Blender -Y / glTF +Z is forward.
- **Trail fork direction sign** (trail-double-fork-direction-sign.glb): Two routed timber arrows marked TRAIL and CREEK. Both arrow silhouette and text are editable. Meters; base is world floor datum. Blender -Y / glTF +Z is forward.
- **Timber and gravel trail steps · 4 rises** (trail-four-rise-timber-gravel-steps.glb): Four timber risers and captive gravel treads, with checked start and end positions for repeated grades. Width 1.20 m; first tread toward Blender -Y/+Z in glTF. Snap start at (0, -0.60 m depth, 0 rise) in Blender; opposite landing 0.56 m higher.
- **Creek overlook straight platform bay** (trail-overlook-platform-straight.glb): Repeatable timber decking bay with embedded rail and clear ends. No return/end rails included. Width 1.80 m. Repeat left/right bay centers at 1.80 m spacing using deck markers. Surface is 0.153 m above base. Guard side faces creek (+Z in glTF).
- **Portable trail closure barricade** (trail-portable-closure-barricade.glb): Portable timber A-frame with amber trail-closure sign. No gameplay toggle or blocking collider bundled. Meters; base is world floor datum. Blender -Y / glTF +Z is forward.

## Repeatable trail fittings

Repeat the overlook center 1.80 m along X. The rail and deck board end planes match exactly. The piece is deliberately open at both ends for repetition; provide any return/end protection separately. Steps cover a 1.20 m square bay with four 0.14 m rises and a 0.56 m high landing. Use the paired landing anchors to attach adjoining treatment.

## QA

Verified exported triangle counts, closed outward-facing solids, finite measured GLB bounds, and the repeatable end planes directly from exports. Sign lettering and decorative map surfaces are deliberately planar.

![Assembled props](Park-Trails-and-Wayfinding-Kit-Assembled.jpg)
