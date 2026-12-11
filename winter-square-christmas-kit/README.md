# Town Square Christmas

Four fictional small-town Christmas props coordinated with the existing decorations. No simulated seating, collision, dynamic lights or historical claims are provided.

![Assembled props](Town-Square-Christmas-Assembled.jpg)

## Fit and placement

Every asset uses an editable ground-centered root with no rescale. Blender +Z is up; storefront/public-facing front is Blender −Y (GLB +Z). glTF uses meters with +Y up. Every named datum is exported as an empty and repeated in its sidecar.

- Attach the front of the existing [3 m straight C9 strand](../christmas-starter/christmas-lights-c9-straight.glb) at `light-left` with no yaw or rescale; +X runs to `light-right`. The datums are at x=±1.5 m, y=−0.085 m (Blender), z=+2.45 m. The center hanger is optional.
- The plinth’s raised `tree-seat` (z=0.29 m) supports the existing [decorated fir](../christmas-starter/christmas-tree-decorated-fir.glb) at its own ground origin.
- The ornament is a separate 0.96 m diameter ball on a fixed pavement base, not a lawn set or hanging attachment.
- Left/right sit datums on the bench mark the seat surface only; use game-side interactions as needed.

## Assets

- **Civic Christmas Tree Plinth** · [winter-square-tree-plinth.glb](winter-square-tree-plinth.glb) · 544 tris
- **Giant Civic Ornament and Base** · [winter-square-ornament-fob.glb](winter-square-ornament-fob.glb) · 798 tris
- **Town Square Holiday Photo Bench** · [winter-square-photo-bench.glb](winter-square-photo-bench.glb) · 1,332 tris
- **Freestanding 3 m Plaza Light Frame** · [winter-square-light-frame.glb](winter-square-light-frame.glb) · 1,044 tris

See [the fit evidence](fit-proof.json) for checked physical dimensions and locators.
