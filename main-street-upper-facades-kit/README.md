# Upper Façades

Low-poly Main Street modules for generic period-compatible blockouts, not surveyed historical façades.

| Asset | Triangles | Placement |
|---|---:|---|
| Main Street upper brick sash bay | 64 | From bay start, place original insert at (24,36,−3) inches. True opening 36×48 inches. |
| Main Street upper solid brick infill | 12 | Put exterior face on Z=0 and snap at X=48 in. No masonry shoulders project across neighboring bay boundaries. |
| Cast sandstone sill for 36-inch upper sash | 32 | Place at exterior rough sill center, X=+24 and Y=+36 from bay start. No polygon rises above the opening sill plane. |
| Flat cast sandstone lintel for upper sash | 32 | Place at exterior rough header center, X=+24 and Y=+84 from bay start. Keep masonry behind as the structural opening host. |

![Assembly overview](Upper-Facades-Assembled.jpg)

## Registration

GLB coordinates are meters, +Y up and +Z facing the street. All brick bay faces begin left at X=0 and finished floor Y=0. The exterior is at Z=0; the 6 in wall has its interior face at Z=−6 in and the opening inserts place at Z=−3 in. Multiply design inches by exactly 0.0254. The original packed masonry image has a whole horizontal texture repeat at every 12 inches and 3-inch course spacing. Brick facing, opening returns and interior are separate material slots. The render includes example glazing/collision context only; the individual host GLBs do not include glass or collision.

Each bay repeats at exactly 48 in. Use four repeats to span a 192 in store. The 36×48 in opening clears from X=6…42 and from Y=36…84 local. Put the existing [36×48 sash](../commercial-openings/README.md) at (+24,+36,−3) inches, the cast sill at (+24,+36,0), and the lintel at (+24,+84,0). Set the bay origin to the upper finished floor; decorative sill/lintel outside the hole do not change the existing sash profile. The upper solid bay swaps at the same pitch.

The Blender source carries the packed brick image, an assembled backdrop and one edit scene per asset.
