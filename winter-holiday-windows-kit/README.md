# Holiday Window Displays

Four reusable winter retail-display props designed for the 96 × 60 in commercial opening. This is interior set dressing, not a window frame, wall cutout, or historical reconstruction.

![Assembled props](Holiday-Window-Displays-Assembled.jpg)

## Fit and placement

Every asset uses an editable ground-centered root with no rescale. Blender +Z is up; storefront/public-facing front is Blender −Y (GLB +Z). glTF uses meters with +Y up. Every named datum is exported as an empty and repeated in its sidecar.

For the example, treat the inner sill opening’s center-bottom as local X=Z=0 and its glass plane as Blender local Y=−0.43 m. Put the platform at local (0, 0, 0) then place props relative to it as below. Shift the whole arrangement toward the front only while preserving the clearance to glass.

| Model | Relative Blender X / Y / Z (m) |
|---|---|
| Gift stack | +0.660 / −0.142 / +0.160 |
| Brass bauble display | −0.580 / −0.010 / +0.320 |
| Dress form | +0.145 / +0.080 / +0.320 |

Upper deck surface is +0.320 m, lower deck is +0.160 m. The maximum exact 96 × 60 in opening is 2.4384 × 1.524 m. The proof frame is a display guide, not a republished building-kit asset. The dress form is static and not wearable.

## Assets

- **Wrapped Holiday Gift Stack** · [winter-holiday-window-gift-stack.glb](winter-holiday-window-gift-stack.glb) · 1,184 tris
- **Holiday Ornament Counter Display** · [winter-holiday-window-bauble-display.glb](winter-holiday-window-bauble-display.glb) · 1,462 tris
- **Holiday Shop Window Dress Form** · [winter-holiday-window-dress-form.glb](winter-holiday-window-dress-form.glb) · 728 tris
- **Tiered Holiday Store Display Platform** · [winter-holiday-window-tiered-platform.glb](winter-holiday-window-tiered-platform.glb) · 576 tris

See [the fit evidence](fit-proof.json) for checked physical dimensions and locators.
