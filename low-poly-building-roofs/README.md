# Low-Poly Building Roofs

Low-poly roofs for the building kit: 6:12 gable sections for 16 and 24 ft deep houses with gable ends and hip ends, shed porch roofs, flat roof tiles with parapets and a corner, a roof chimney and an exterior chimney. Real-world sizes; the main models are about 24 to 248 triangles.

Pieces: 16 ft Gable Roof Section (BR-01), 16 ft Gable Roof Half Section (BR-02), 24 ft Gable Roof Section (BR-03), 24 ft Gable Roof Half Section (BR-04), 16 ft Gable End (BR-05), 24 ft Gable End (BR-06), 16 ft Hip Roof End (BR-07), 24 ft Hip Roof End (BR-08), 8 ft Porch Roof (BR-09), 4 ft Porch Roof (BR-10), 8 ft Flat Roof Tile (BR-11), 4 ft Flat Roof Tile (BR-12), 8 ft Parapet (BR-13), 4 ft Parapet (BR-14), Parapet Corner (BR-15), Roof Chimney (BR-16), Exterior Chimney (BR-17).

Part of the low-poly building kit with [Low-Poly Building Walls](../low-poly-building-walls/README.md), [Low-Poly Building Floors](../low-poly-building-floors/README.md), [Low-Poly Building Stairs](../low-poly-building-stairs/README.md). The [demo house](Building-Kit-Demo-House.jpg) is built only from kit pieces plus the existing door and window sets.

## Grid and snap rules

All four building folders share one grid, so any piece snaps to any other:

- **Grid:** 4 ft cells (1.2192 m). Every piece's origin sits on a grid point. Rotate pieces only in 90 degree steps about Y, around the origin.
- **Storeys:** 9 ft (2.7432 m) floor to floor. A storey's floor top is at its origin height; walls stand on it and the next floor tile sits on the wall tops.
- **Walls:** 6 in (0.1524 m) thick and centered on grid lines. A wall runs along +X from its origin, with the outside face toward +Z. Close every outside corner with a Corner Post and every half-wall end with a Half Wall Post.
- **Floor tiles:** extend +X and -Z from their origin (the origin is their front-left corner). The wood top is at 0 and the white underside is the ceiling of the room below. Leave tiles out to open a stairwell.
- **Foundations:** run under the outer half of an exterior wall line, from the floor down 2 ft; grade is 18 in (0.4572 m) below the floor. Close outside corners with a Foundation Corner.
- **Doors and windows:** door walls fit the `door-frames` and `door-leaves` sets (38 x 84 in opening); window walls fit the `windows` set (36 x 48 in opening, 36 in sill). Each wall's sidecar lists where to put those origins in `extensions.building_kit.fit`.
- **Gable and hip roofs:** 6:12 pitch with 12 in eaves, for 16 ft or 24 ft deep houses. The origin is on the ridge line at the top of the walls (a full storey above the floor), on a grid point halfway across the house. Sections run +X; Gable Ends and Hip Roof Ends cap the start of a run, so turn the far one 180 degrees.
- **Porch roofs:** hang off a house wall at its wall line, cover an 8 ft deep porch and rest on Porch Posts set 8 ft out from the wall line, which are exactly tall enough to meet the beam.
- **Stairs:** one storey tall. The straight stair fills 1 x 3 cells and the L stair 2 x 3 cells; leave those floor tiles out above them. Their railings share the stair's origin.

Every sidecar lists its grid points in `snap_points` (type `building-grid-point`) and repeats these numbers in `extensions.building_kit`.

## Files

Built with [Sculta](https://github.com/wrong-nebula/sculta) (npm `sculta-3d`) from short Sculta-Pipe scripts in [src](src/). Each main GLB uses meter units, Y up and +Z forward (the outside face). Parts are separate nodes under one root, and each finish is its own flat material named `<Part> · <Piece>`, so it can be recoloured by name in code (siding, trim and roofing share part names across the kit).

Every model has two LODs: `-lod1` and `-lod2`. LOD 2 drops the siding laps and floor seams, the busiest small parts. Each model has a `<slug>.metadata.json` sidecar (schema v1) next to its GLB and `<slug>.webp` preview, tagged `low-poly` and `claude`.

This kit is separate from the [modular house shell](../modular-house-shell-kit/README.md) and the floor-plan kits; it uses its own 4 ft grid.

See the [rendered lineup](Low-Poly-Building-Roofs-all-17.jpg) or [catalog](catalog.json).
