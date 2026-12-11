# Brick Storefront Bays

Low-poly Main Street modules for generic period-compatible blockouts, not surveyed historical façades.

| Asset | Triangles | Placement |
|---|---:|---|
| Main Street 12 in brick pier | 12 | Put exterior face on Z=0 and snap at X=12 in. No masonry shoulders project across neighboring bay boundaries. |
| Main Street 24 in brick infill | 12 | Put exterior face on Z=0 and snap at X=24 in. No masonry shoulders project across neighboring bay boundaries. |
| Main Street 36 in brick infill | 12 | Put exterior face on Z=0 and snap at X=36 in. No masonry shoulders project across neighboring bay boundaries. |
| Main Street brick restaurant window bay | 64 | From bay start, place original insert at (54,24,−3) inches. True opening 96×60 inches. |
| Main Street brick single-door bay | 44 | From bay start, place original insert at (30,0,−3) inches. True opening 38×84 inches. |
| Main Street brick double-door bay | 44 | From bay start, place original insert at (48,0,−3) inches. True opening 76×84 inches. |
| Main Street half-foot setback party wall | 12 | Place at X=boundary−6 in, Z=0, and start at the chosen grade. Party geometry owns Z=−360…−6 in; the storefront facade owns Z=−6…0. |

![Assembly overview](Brick-Storefront-Bays-Assembled.jpg)

## Registration

GLB coordinates are meters, +Y up and +Z facing the street. All brick bay faces begin left at X=0 and finished floor Y=0. The exterior is at Z=0; the 6 in wall has its interior face at Z=−6 in and the opening inserts place at Z=−3 in. Multiply design inches by exactly 0.0254. The original packed masonry image has a whole horizontal texture repeat at every 12 inches and 3-inch course spacing. Brick facing, opening returns and interior are separate material slots. The render includes example glazing/collision context only; the individual host GLBs do not include glass or collision.

Horizontal joints butt by nominal width, not visible brick lines. The façade shell occupies Z=−6…0 in. At each shared store boundary, center the 12-inch party wall by putting its X origin 6 inches left of the boundary. It occupies only the keyed rear volume Z=−360…−6, so it touches but never duplicates the front slab. Port collision as side jamb/header volumes; do not drop a collision plane across the aperture. Existing [Commercial Openings](../commercial-openings/README.md) supplies the independent glass and frame assets.

The Blender source carries the packed brick image, an assembled backdrop and one edit scene per asset.
