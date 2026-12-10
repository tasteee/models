# Manufactured-Home Exteriors

Original low-poly residential placement modules. No claim is made about the exact geometry or historical appearance of any individual home.

| Asset | Triangles | Placement |
|---|---:|---|
| Ribbed under-home skirting, 48 in | 156 | Corner datum at grade. Repeat on a 48 in X pitch; top track is 30 in above grade. This is an appearance/placement module, not a real foundation specification. |
| Louvered under-home skirt bay | 352 | Mates on the same 48 in pitch and 30 in top track as the straight module. Place flat on skirt frontage. |
| Utility-access under-home skirt bay | 500 | Replaces one 48×30 in skirt bay. Static closed pose. Center anchor locates the door for future interactivity. |
| Compact 24 in wood porch stairs | 496 | 42 in wide by 48 in run; lower walking datum is grade and top is +24 in. Attach the upper landing to matching landing-top; this static art has no supplied physics. |
| Compact 24 in high wood porch landing | 472 | 42×42 in deck, finished height 24 in. Attach stair landing-top at front (d=0); rear threshold-top is also 24 in. |

The 48×30 in straight, vent and utility spans are alternate physical geometry on identical mating edges. The compact stairs and 24 in landing differ in material, proportions and built-up rails from the original Street-to-Door concrete entry pieces. Vertically ray-sampled the four risers and continuous landing in the assembled pose; no gameplay controller or collision behavior is claimed.

## Usage

Each model exports individually in meters, +Y up, +Z authored front. The Blender collection instances and staging surfaces are for illustration only. Static props; physics, gameplay and custom graphic content are not configured. Use authored locator nodes where supplied.

## Verification

Reopened each GLB, compared accessor-derived geometry and bounds to the authored asset, checked origins and attachment nodes, converted and reopened individual WebPs, and validated JSON against the repository schema.

![Assembled props](Manufactured-Home-Details-Assembled.jpg)
