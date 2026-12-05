# Christmas Starter

Five original stylized mid-poly props at real-world scale. Use each GLB independently.

| Asset | Placement |
| --- | --- |
| Decorated Christmas fir | Floor pivot centered under the woven collar; 2.24 m tall with star. |
| Candy-cane yard stake | Pivot at lawn grade; 0.74 m visible, 0.11 m stake below. Duplicate or rotate it along a path. |
| C9 lights, straight | 3 m horizontal run; small wire sag. |
| C9 lights, swag | 3 m horizontal run; 28 cm wire sag before bulbs. |
| C9 lights, corner | Planar 90° turn; 1 m run along each axis. Mirror the module for the opposite turn if your editor supports it. |

![Christmas Starter](Christmas-Starter.jpg)

## Attaching the light strands

GLBs are in meters, with +Y up. The start pivot is `[0, 0, 0]`, and the strand enters along local +X. Use the embedded `snap_start` and `snap_end` nodes or the sidecar coordinates:

- Straight and swag end at `[3, 0, 0]`; the next piece continues along +X.
- Corner ends at `[1, 0, -1]`; the next piece continues along −Z.
- Place the next module's start at the previous end and rotate it to follow that end's direction. Keep modules at 1× scale for these distances. The corner and all strands are decorative, with no colliders.
- Bulbs have separate named emissive materials. They look lit in a compatible renderer; light casting, bloom, and blinking depend on the game, and aren't built into these assets.

[See the three modules assembled on an example eave](Christmas-Lights-Installed.jpg).
