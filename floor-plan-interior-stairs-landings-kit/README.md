# Stairs & Landings

Original low-poly residential placement modules. No claim is made about the exact geometry or historical appearance of any individual home.

| Asset | Triangles | Placement |
|---|---:|---|
| Interior two-rise split-level transition | 20 | Finished lower datum 0; first +6 in, high side +12 in. Width 48 in. From +Z toward 0, two 12 in deep treads; high-side seam at (0,12,0) inches. No stairs or joists overlap the house landing; choose collision within the game. |
| Straight interior stair, 9 ft rise | 132 | 42 in across X, 164 in run in +Z, 16 × 6.75 in rises to 108 in. High-side floor seam at (0,108,0) inches. Open plan flight has no rails or gameplay collision. |
| L-turn interior stair, 9 ft rise | 158 | Each flight 42 in wide with eight 6.75 in rises. Approach from +Z to first flight, turn toward +X at the 54 in landing, and exit at (103,108,-21) inches. No opening or safe code claim. |
| Independent interior stair landing | 24 | Origin is front upper-floor datum; body is 6 in below it. Align the approach and exit rails to their own wall or drop. Decorative, no collider. |
| Low-poly interior landing rail | 132 | 36 in between rail posts; optional standalone trim. Avoid placing post over the stair landing approach. |

Material faces are separate primitives on each main stair. The 12 in transition is a closed 48 in wide profile, high landing anchor (0, .3048, 0) m, lower approach (0, 0, .6096) m. The straight 9 ft model has a flush high seam at (0, 2.7432, 0) m; its lower approach is at (0, 0, 4.1656) m. The L-turn upper seam is (2.6162, 2.7432, -.5334) m. L-turn flight legs are 42 in wide. The standalone rail does not belong in the opening. Buildable staircase safety, gameplay collision and code are not implied.

## Usage

Each model exports individually in meters, +Y up, +Z authored front. The Blender collection instances and staging surfaces are for illustration only. Static props; physics, gameplay and custom graphic content are not configured. Use authored locator nodes where supplied.

## Verification

Reopened each GLB, compared accessor-derived geometry and bounds to the authored asset, checked origins and attachment nodes, converted and reopened individual WebPs, and validated JSON against the repository schema.

![Assembled props](Stairs-and-Landings-Assembled.jpg)
