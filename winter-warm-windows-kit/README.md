# Warm window inserts

A matched art set for static occupancy hints at night. The amber room and half-drawn curtain fit the library's 36 × 48 opening (36 in sill). The brighter occupied shop and unoccupied charcoal liner are alternatives for the same 96 × 60 storefront opening (24 in sill). These are shallow interior proxies meant to be seen from the street; they don't replace the host glazing, collision or a modeled interior.

## Place and control

Place at the host's rough-opening bottom center, on the wall midplane. Model meters, glTF +Y up and +Z into the street; the attached window insert stays entirely behind the 6-in wall's interior plane (local Z = −0.0762 m). No scaling. Use one insert per opening. The supplied storefront profiles remain unchanged. [Measured placement proof](fit-data.json) uses the actual storefront window GLBs.

| Insert | Named emissive material | Starting state |
|---|---|---|
| 36 × 48 Amber evening room | `WinterRoom_Amber_Emission` | On |
| 36 × 48 Half-drawn curtains | `WinterRoom_CurtainRoom_Emission` | On |
| 96 × 60 Occupied shop | `WinterShop_Interior_Emission` | On |
| 96 × 60 Unoccupied shop | None | Off |

Clone materials per placed instance before changing the emission. Toggling strength to zero preserves all mesh and fit. Use the matching unoccupied liner when even the unlit interior silhouette should be hidden. Existing pane glass, exposure, tone mapping, optional light spill and game-life scheduling are renderer/game decisions, not provided by the GLBs.

![Assembled props](Warm-Windows-Assembled.jpg)
