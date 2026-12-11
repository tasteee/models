# Rear Service Fronts

Original low-poly residential placement modules. No claim is made about the exact geometry or historical appearance of any individual home.

| Asset | Triangles | Placement |
|---|---:|---|
| Rear service masonry door host | 96 | 84 in wide masonry host; 38 × 84 in clear portal. Pivot at facade and finished floor. Door leaf separate. |
| Rear service steel door leaf | 188 | Place its origin at host leaf-hinge, spacing to the floor is modelled. Art only, no gameplay articulation supplied. |
| Rear freight bay masonry host | 84 | Origin at finished dock level. Align dock-center with raised loading platform rear-dock-flush; leave shutter out to keep open. |
| Rear rolling freight shutter | 228 | Clean static pose inside the 96×108 in freight bay. No operation profile. |
| Eight-foot raised loading dock | 320 | Top +42 in above modeled grade. 96 in across, 60 in deck projection. Match freight-bay dock-center to rear-dock-flush. No loading physics. |

The door host and leaf are separate. The freight host and shutter are also separate, and the host dock-center node aligns to the loading platform rear-dock-flush node at +42 in height. These are decorative commercial pieces, not approved load-bearing or access hardware.

## Usage

Each model exports individually in meters, +Y up, +Z authored front. The Blender collection instances and staging surfaces are for illustration only. Static props; physics, gameplay and custom graphic content are not configured. Use authored locator nodes where supplied.

## Verification

Reopened each GLB, compared accessor-derived geometry and bounds to the authored asset, checked origins and attachment nodes, converted and reopened individual WebPs, and validated JSON against the repository schema.

![Assembled props](Rear-Service-Fronts-Assembled.jpg)
