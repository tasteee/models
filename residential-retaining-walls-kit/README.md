# Retaining Walls & Caps

Original low-poly residential placement modules. No claim is made about the exact geometry or historical appearance of any individual home.

| Asset | Triangles | Placement |
|---|---:|---|
| Split-face retaining block run, 48 in | 348 | Repeat at 48 in pitch. Base centerline ports at x=0 and 48 in, centered around depth zero; cap bed sits exactly 18 in above grade. Nominal 11 in body depth. Cosmetic, no excavation/support behavior. |
| Split-face retaining block 90° corner | 336 | Connect run-in to X-direction wall at origin; returning port is (24,0,24) in (X,Y,Z inches). Rotate the next straight run so its +X points along +Z. Add the separate matching corner cap. |
| Retaining block stepped end | 204 | High end at x=0 (18 in top). Steps are 12 and 6 in down the run. Single model can turn 180° to serve the opposite orientation; face remains intentionally simple. |
| Straight retaining cap, 48 in | 40 | Seat at +18 in wall cap bed. Overhangs on both face sides, never past a straight run endpoint. Decorative face cap. |
| 90° retaining block corner cap | 32 | Seat at +18 in corner block’s cap bed, align named seat datums. Exits into a separately placed straight coping cap. |
| Landscape timber retaining run, 48 in | 272 | 48 in pitch; same general 18 in height as block system, but 7.5 in wood profile. Use timber corners and ends rather than the wider split-face block parts. |
| Lapped timber retaining 90° corner | 228 | Centerline 24×24 in with same footprint convention as block but 7.5 in timber width. Rotate the next straight run once at run-out. |
| Timber retaining stepped end | 168 | High join at x=0, 36 in total. Orient toward grade; no cap module is required for the wood profiles. |

Runs repeat at 48 in. Their centerline ports go from (0,0,0) to (48,0,0) inches in +X. Corner ports are (0,0,0) and (24,0,24) inches; turn the outgoing section so that its +X points toward the installed corner’s +Z return. Set straight and corner coping at +18 in height. Reversible stepped ends join high and finish toward lower grade; profiles for concrete and timber differ in depth and should not be mixed.

## Usage

Each model exports individually in meters, +Y up, +Z authored front. The Blender collection instances and staging surfaces are for illustration only. Static props; physics, gameplay and custom graphic content are not configured. Use authored locator nodes where supplied.

## Verification

Reopened each GLB, compared accessor-derived geometry and bounds to the authored asset, checked origins and attachment nodes, converted and reopened individual WebPs, and validated JSON against the repository schema.

![Assembled props](Retaining-Wall-Edges-Assembled.jpg)
