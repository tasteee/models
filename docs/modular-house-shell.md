# Comanche modular house shell

Finished, low-poly house shell pieces for the Comanche game art library. These are game geometry and generic period-compatible art, not real construction plans or a surveyed reconstruction. Compared with the walk-around lot, the walls, gables, roof and ceiling are now independent parts, not one bespoke stage.

[Exterior assembly](../modular-house-shell-kit/House-Shell-Assembled.jpg) · [Inside the room](../modular-house-shell-kit/House-Shell-Interior.jpg) · [Cutaway](../modular-house-shell-kit/House-Shell-Cutaway.jpg)

## What’s included

- Three wall reference exports: solid, **38 × 84 in** rough door opening, and **36 × 48 in** rough window opening with a **36 in** sill. Generated walls can carry more than one opening, and positioning is measured in quarter-inch ticks.
- Six-inch floor with independently replaceable finished top, exposed edge and underside. If another room is below, its ceiling is this slab’s underside; don’t add another slab just to change the ceiling finish.
- Independent thin ceiling for a top-floor room, when no second floor sits above it.
- Gable end, both roof slopes, ridge, eave fascia and soffit, and gable rake trim. Profiles are calculated from shared wall/roof dimensions rather than stretched to fit.
- Fourteen named finish presets with embedded, repeating, meter-scale UVs. The exterior and room-side wall faces are independent; brick, siding, hardwood and tile are example finishes, not duplicate wall models.

![Outside the assembled sage cottage](../modular-house-shell-kit/House-Shell-Assembled.jpg)

## Resize the structure, not the GLB

The catalog GLBs are drop-in references at their supplied dimensions. For a new width, wall run, opening arrangement or roof pitch, resize the recipe instead of scaling the baked meshes: that preserves the rough openings, wall thickness, slab thickness, and material repeat. The roof uses a centered gable ridge with a **3:12 to 12:12** pitch range, when the chosen ceiling thickness clears the slope. It does not generate hips or valleys.

Edit a copy of [Sage Cottage](../modular-house-shell-kit/presets/sage-cottage.json), [Brick Longhouse](../modular-house-shell-kit/presets/brick-longhouse.json), or [Small Workroom](../modular-house-shell-kit/presets/small-workroom.json). From the kit folder run:

```bash
blender -b --python build_house_shell.py -- --preset presets/sage-cottage.json
```

The [Blender builder](../modular-house-shell-kit/build_house_shell.py) writes the selected preset’s editable assembly and test export under `room-fixtures/`. It needs neighboring source scripts and the bundled [finish textures](../modular-house-shell-kit/finish-textures/README.md), not a network connection or third-party Blender add-on. It is not a modification to the game editor.

## Fit contract

- Source axes are Blender X width, Y depth, Z up. GLB uses meters, +Y up, +Z forward; Blender coordinates export as `(x,z,-y)`. Four ticks are one inch.
- Finished floor is **Z = 0** in Blender; floor thickness goes downward. Outer front/back walls own the corner thickness. Side walls use the clear space between them, so two wall pieces don't occupy the same volume.
- Wall-top, gable-bottom and roof-bearing share a datum. The ridge rises by the recipe’s `riseTicks` across half the wall span. Soffit, fascia, rake and ridge use that same roof envelope. The ridge remains on the tick grid.
- Placement nodes mark the assembled floor, ceiling, bearings, ridge and each opening’s rough sill and head. They are reference nodes, not widgets or collision logic. The sample door and window leaves are scene staging only and aren’t part of the shell exports.
- Standalone roof closures use their shared meeting faces where the roof assembly supplies the adjoining part; don't stack a generic box behind the visible trim. The largest editable Blender demo includes room context that is not published as individual models.

## Verification

See [fit report](../modular-house-shell-kit/fit-report.json). Three distinct widths, depths and pitches were checked from their exported GLB triangles, including open holes, floor/ceiling separation, corner ownership, roof underside, and gable seams. No changes were made to the game, and runtime interaction/collision is not claimed.
