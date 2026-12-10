# Fence Transitions

Five original residential fence infills and transitions authored against the Modular Fence Kit profiles. Existing fences and animated gates are unchanged.

| Asset | Triangles | Placement |
|---|---:|---|
| Residential chain-link 0.60 m gap filler | 756 | Planar span starts at X=0 and ends at +0.600 m. Existing posts are reused, not included. |
| Residential chain-link stepped bay | 1628 | X=0 at lower grade, end [1.2,0.20,0] m on upper grade, for an exact 20 cm rise. Center post included, end posts not included. |
| Chain-link fence-to-house end | 1104 | Connect existing post center at X=0. Wall plane is X=+0.600 m, +Y up, same rails and mesh elevations as chain-yard. |
| Cedar privacy fence 0.60 m gap filler | 436 | Span from X=0 to +0.600 m; three existing rail heights of 0.320, 0.940 and 1.530 m. Reuse existing start and end posts. |
| Cedar privacy fence-to-house end | 568 | Connect existing post center at X=0 and siding plane at +0.600 m. Wall fastener motif is visual, not structural guidance. |

![Assembly overview](Fence-Transitions-Assembled.jpg)

## Snapping

The original chain-yard rails are centered at 1.195 m (+Y above grade) and these pieces preserve that elevation. Cedar rear rails remain at 0.320, 0.940 and 1.530 m. Units are meters with +Y up; +Z is viewer front. The original walk gate is the 1.20 m [chain-yard walk gate](../modular-fence-kit/fence-chain-yard-walk-gate.metadata.json) with included end posts; use its existing clips and keep its −Z swept zone unobstructed. Align neighbor pieces using snap-start/snap-end, not visual bounds. All short, stepped and wall-end modules keep separate end posts out of the exports; the stepped bay does include a center post. Section is static art; add game collisions separately.
