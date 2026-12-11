# Modular Streets: Sidewalks, Terrain and Drainage

18 generic low-poly models: six sidewalks and curbs, six terrain edges, and six drainage pieces. These are reusable world modules, not a reconstruction of a real place.

![Assembled example](Modular%20Streets%20-%20Assembled.jpg)

## Build a run

Use 1.0 scale and Y-up. Put the first station at the road-surface datum, then advance +X by **2 m** for each straight station. At each station choose one sidewalk, one terrain edge and one drainage module. Anchor them at the **same origin**; the appropriate side offsets are already modeled. Roadway is preview context, not a supplied module.

| Family | Straight strip location in GLB | Shared edge |
|---|---|---|
| Sidewalk | Z 0 to −1.8 m | 0.15 m finished sidewalk and curb at the ends |
| Terrain edge | Z −1.8 to −3.0 m | Y 0.15 m at sidewalk, tapering to Y 0.10 m at swale |
| Drainage | Z −3.0 to −5.0 m | Y 0.10 m at banks; Y −0.385 m at invert |

The four-meter sidewalk skips an extra station. The sidewalk and swale turns have their own named `join-in` and `join-out` nodes, like the other pieces. Match the outgoing and incoming frames **within the same family**, with their forward directions aligned, not opposed. The sidewalk turn and swale turn can each connect straight modules in their own family; they are not a matched three-strip curved cross-section. The terrain edge pieces are straight. These are deliberately metric modules and don't automatically match older imperial pieces.

The [example layout](sample-layout.json) records the rendered asset placements. [Fit report](fit-proof.json) records exported vertex and snap-node checks. All three culvert barrels have modeled bores, not painted black disks. The cover grate is decorative world geometry, and no runtime physics, collisions, water flow or editor integration is included. The tactile ramp is game art, not a construction or accessibility specification.
