# Foundations & Split Levels

Original low-poly residential placement modules. No claim is made about the exact geometry or historical appearance of any individual home.

| Asset | Triangles | Placement |
|---|---:|---|
| Slab-edge foundation run, 48 in | 36 | Walk finish top is local 0. Main body centered about the run axis, ±6 in; footing ±9 in, bottom −24 in. Snap +X at a 48 in pitch. No structural/engineering use. |
| Slab-edge foundation 90° corner | 60 | Top datum 0. At run-out (24,0,24), rotate the next straight so its +X points along world +Z. Same footing and edge section as straight reference. |
| Pier-and-beam masonry skirt, vented 48 in | 276 | Scale differs from manufactured-home vinyl; top datum 0, depth −24 in to ground. Runs repeat every 48 in. Cosmetic infill not load-support geometry. |
| Masonry pier with separate beam pad | 320 | Origin at the grading datum above a recessed precast pad. Beam seat +25.25 in relative to datum. Do not infer structural capability or load capacity. |
| Stepped split-level footing, 12 in drop | 72 | High at x=0, low run out at x=48 and Z-up level −12 in. Same full-width stem and footing footprints as the compatible modules. This is visual detailing, not buildable construction documentation. |

Finished slab-edge and skirt placement reference is (0,0,0); many assets extend below it. Run module uses a 48 in repeat, compatible 24×24 in centerline turn and 12 in lower stepped end. The visible skirt and pier are independent art assets, not a structural foundation recipe.

## Usage

Each model exports individually in meters, +Y up, +Z authored front. The Blender collection instances and staging surfaces are for illustration only. Static props; physics, gameplay and custom graphic content are not configured. Use authored locator nodes where supplied.

## Verification

Reopened each GLB, compared accessor-derived geometry and bounds to the authored asset, checked origins and attachment nodes, converted and reopened individual WebPs, and validated JSON against the repository schema.

![Assembled props](Foundations-and-Split-Levels-Assembled.jpg)
