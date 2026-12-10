# Storefront Frontage Kit

Eight low-poly outdoor facade modules: striped shed awning, rounded canvas door hood, folded metal canopy, double-entry surround, display-window surround, cast-stone sill, flat cabinet sign, and projecting blade sign. The examples are illustrative, not a reconstruction of a particular business.

## Fit and use

- Units are metres in GLB; local +Y is up and +Z points outside. All mount origins are on the **exterior face** of the wall at Z=0. The commercial door/window inserts use the **wall midplane**, so move the trim or sill 3 in outward from the opening origin on a 6 in wall. See [fit-data.json](fit-data.json) for named attachment positions. On other wall thicknesses, use half the actual wall thickness.
- Place the 76 × 84 in entry surround and 96 × 60 in window surround at their matching rough opening’s exterior bottom center. Jamb and head trims are outside the opening; the sill is below it. The wide commercial profiles still need to be registered in the game. This kit does not edit the game or add glazing/door behavior.
- Awnings project into the street. The striped valance drops 5 in below its mount datum; the rounded valance drops 4 in. Set their height accordingly. The metal canopy mounts at the base of its support plates.
- Both signs have an `insert-cream` material with UV-mapped sign surfaces. Add the art as a material texture; no business artwork is baked in.
- One mesh per GLB, 1–3 opaque materials, no bundled textures or additional LODs. Each model is authored as a small static mesh. These are trim/dressing with **no included collider**; existing wall and opening physics remain authoritative. If a projecting canopy needs to block traversal, supply a separate simple game collider.
