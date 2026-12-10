# Rear Entries & Stoops

Original low-poly residential placement modules. No claim is made about the exact geometry or historical appearance of any individual home.

| Asset | Triangles | Placement |
|---|---:|---|
| Two-rise concrete back stoop | 20 | 48 in W, local 0–12 in rise on two 6 in steps, rear threshold centered at (0,12,-30) inches. The old three-rise front steps are a different piece. |
| Broad slider threshold step | 20 | 84 in overall width and 6 in top. Designed to sit against existing framing; does not prescribe door opening width or height. |
| Covered side-entry canopy | 384 | Place rear eave at chosen elevation (example +84 in above local grade). 48 in wide and projects 48 in. No door geometry or mandated door opening. |
| Low timber back landing | 384 | 48×36 in rectangular landing, top +6 in above local grade, no stairs or guard; rear threshold anchor is provided. |
| Rear-entry ribbed mud mat | 136 | Decorative edge at rear threshold. Place on stoop or deck top rather than letting it alter the threshold elevation. |

Anchor measurements are GLB meters, with +Y up and +Z toward the yard. The back stoop threshold is at (0, .3048, -.762); the slider threshold is at (0, .1524, -.4572); the low timber landing threshold is at (0, .1524, -.9144). The side-entry awning has a wall mount origin at its rear eave, nominally 84 in above grade. Neither the broad sill step nor the canopy imposes a door opening. The kit does not replace the previous front-entry or manufactured-home components.

The 48×30 in straight, vent and utility spans are alternate physical geometry on identical mating edges. The compact stairs and 24 in landing differ in material, proportions and built-up rails from the original Street-to-Door concrete entry pieces. Vertically ray-sampled the four risers and continuous landing in the assembled pose; no gameplay controller or collision behavior is claimed.

## Usage

Each model exports individually in meters, +Y up, +Z authored front. The Blender collection instances and staging surfaces are for illustration only. Static props; physics, gameplay and custom graphic content are not configured. Use authored locator nodes where supplied.

## Verification

Reopened each GLB, compared accessor-derived geometry and bounds to the authored asset, checked origins and attachment nodes, converted and reopened individual WebPs, and validated JSON against the repository schema.

![Assembled props](Back-Doors-and-Stoops-Assembled.jpg)
