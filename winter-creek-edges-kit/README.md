# Winter Creek Edges

Original game-art overlays and props for an illustrative winter town. Meters, glTF +Y up and +Z forward. No new collision, historical claim, or automatic visual effects. Keep the host assets intact.

| Model | Triangles | Fit |
|---|---:|---|
| Creek bank shelf ice · 2 m | 392 | Same transform as creek-bank-stepped-two-meter. Repeat at 2 m centers along local X; +Z GLB toward water. Ice top +0.023 m relative to the existing waterline. |
| Creek bank ice · open-water notch | 304 | Same transform as creek-bank-stepped-two-meter. 2 m centers along local X; +Z GLB toward water. 0.89 m wide clear gap at center. |
| Frosted creek slate cluster | 330 | Water-level origin; rock footing extends into water. Rotate and offset freely. |
| Detached creek ice floes | 312 | Water-level origin. Opaque matte-gloss shading; no alpha sorting. |

## Checked

Both 2 m ice assets share identical seam vertices. For the open-water variant, sampled within the authored open water cut: the two retreating wings never stop a downward probe, and the existing bank remains below the water there. Water and bank are separate from winter GLBs.

[Static placement evidence](fit-proof.json)

The editable Blender file has an assembly, edit scenes for each asset, and isolated preview scenes. The scene-only context is not part of any GLB.

![Placement proof](Winter-Creek-Edges-Assembled.jpg)
