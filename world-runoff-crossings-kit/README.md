# World Runoff and Low-Water Crossings

Ten generic pieces for queue slots 91–100. [Assembled preview](World%20Runoff%20and%20Low-Water%20Crossings.jpg). Each is an independent low-poly GLB with preview and metadata.

Extends the [Modular Streets kit](../modular-sidewalks-terrain-drainage-kit/README.md) at unit scale. GLB +Y is up, +X runs along the standard grade and the swale lies in Z −3 to −5 m. At standard ports its banks are at Y +0.10 m and the invert is at Y −0.385 m. Align the named outgoing and incoming frames (both face the direction of travel). Most pieces occupy 2 m. The lawn fade, T-branch and stepped chute span 4 m on the main route.

- The lawn fade intentionally ends at flat +0.10 m grade, not another channel.
- The branch socket adds a third compatible profile at a 90° yaw. The marker sits on the normal shared reference rail and may be outside the visible strip, just like the existing modules.
- The stepped chute ends 0.36 m lower. Translate the next straight module vertically by −0.36 m.
- The flared culvert, rectangular storm box, side inlet, and passage under the driveway span are not black-filled illusions. Openings are modeled and were checked with rays.
- The cross-path grate leaf is its own named mesh, but nothing animates or simulates water by itself. Runtime water flow, collisions and code compliance were not tested.

[Fit proof](fit-proof.json) records comparisons against the exported mesh and socket nodes. Editable Blender source is retained separately.
