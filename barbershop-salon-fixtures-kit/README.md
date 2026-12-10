# Barbershop and Salon

Five original low-poly fixtures for a period barbershop or salon. Not reproductions of surveyed Comanche interiors or appliances.

| Asset | Triangles | Placement |
|---|---:|---|
| Hydraulic salon styling chair | 1300 | Floor datum at hydraulic base center; front faces +Z. Static model, no functional pneumatic simulation. |
| Recessed salon shampoo basin | 900 | Place origin at wall-base center. Visually static basin; no water or collision included. |
| Standing salon hood dryer | 1164 | Place floor-level at pedestal origin. Hood center locator can align a chair; no running appliance or animated swing arm. |
| Oak styling mirror station | 242 | Place wall-base center. MirrorSurface is its own flat UV-mapped glTF node and material; static satin fallback. |
| Wall-mounted striped barber pole | 1504 | Origin is the wall plane centered across mount width, 17.1 in below the existing wall-mount locator. Static graphic; no powered rotation or light. |

![Assembly overview](Barbershop-and-Salon-Assembled.jpg)

## Reuse notes

Meters, +Y up and +Z forward in the individual GLBs. The wall-mounted basin and barber pole register at their wall planes. The styling station includes a named MirrorSurface node and material on a separately targetable UV plane with a satin fallback. The game may replace it with a planar-reflection material. The bowl and hood have modeled recesses, but all five props are static art without physics or powered movement. Each edit scene shares the original asset with the assembled showroom.
