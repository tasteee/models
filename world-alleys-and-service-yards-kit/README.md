# Modular Alleys and Service Yards

Ten low-poly service-boundary assets. Includes the driveway/gutter apron, surface transition, offset masonry wall, loading bypass, recessed cart route, gravel wheel ruts, dumpster enclosure, hinge-based gate leaf, utility cage with separate panel, and a protected foot channel.

[Assembled preview](Modular%20Alleys%20-%20Assembled.jpg) · [Example GLB placements](sample-layout.json)

## Placement

- **Apron:** unscaled, over two 2 m stations. Its X=0 and X=4 ends carry the same sidewalk profile as [Modular Streets](../modular-sidewalks-terrain-drainage-kit/README.md); the front gutter is a local recess, not a continuation of that kit's rear swale. The cut has genuine vertical relief and the water patch is illustrative.
- **Lane and shoulder:** 3.60 m running width. Place at scale 1.0. The lane ends are flat and the center ruts fade out before the seams. These are local service-lane surfaces, not automatic roadway adapters.
- **Gate:** align the gate's root with the wall's gate-hinge datum, and leave the gate at yaw zero when closed. The 2.10 m framed opening extends along +X. Rotate the root around +Y in GLB coords (local +Z in Blender); negative yaw opens it toward the roadway side. The hinges are modeled on that axis. Keep the swept area free of props; no door script is included. Stock dumpsters are separate.
- **Utility cage:** the GLB's world-service-utility-cage::removable-panel front panel is a separate mesh node at the floor datum. The rest of the cage stays when that node is hidden. There is no powered machinery, open/close behavior, or simulation.
- Overall height transitions and layout are visual assets. No game attachment behavior, physics, walkability, collision, code or water-flow compliance is implied.

[Exported-geometry checks](fit-proof.json) cover named port positions, both apron seams, gutter depth, twin-rut recesses, gate pivot, and separate cage panel node.
