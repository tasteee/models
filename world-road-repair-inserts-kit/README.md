# World Road Repair Inserts

Ten modular low-poly pieces for resurfacing streets and dressing active work zones. Slot 41 to 50 in the [world-building checklist](../docs/reusable-world-building-next-100.md). Each file is a standalone world model. Plate hardware and culvert details are illustrative, not construction guidance.

![Blender render of the ten road repairs](World%20Road%20Repair%20Inserts.jpg)

## Place without flicker

Unlike flush decals, parts 41, 42, 44, 45, 46, 47, 49 and 50 start at least **9 mm above** a perfectly flat road at Y=0. Do not add another downward offset to make their hidden bottom coplanar. If used on an uneven or inclined road, check clearance against the actual target mesh or cut the receiver. The ramp is a static 150 mm-class curb transition. Align its top to the walk, not another surface in the same plane.

Parts 43 and 48 are **replacement surface patches** whose bedding extends below the street datum, not overlays. Cut/remove the receiver footprint before placing either. For the manhole collar to work as a visible opening, the host mesh also needs a cutout. The collar mesh itself has a genuine through-hole. Site fit, collision, traversal and water routing are not integrated into the game.

[Exported height and opening checks](fit-proof.json)
