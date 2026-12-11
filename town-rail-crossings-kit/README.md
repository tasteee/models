# Railroad Crossings

Four original low-poly scene modules. These are decorative visual assets only, not safety equipment, live gate controls or a functional rail route.

- **Embedded grade crossing:** 24 × 24 ft. At (0,0,0) glTF is the road start center; the road travels from Z=0 to Z=288 in, X is −144 to +144 in, and the finished approach/rail heads are all at Y=0. The center is timber-planked with real longitudinal clear slots at the rail heads. The two rail centerlines in the panel are Z=114.375 and 173.625 in; 56.5 in clear inside the 2.75-in heads.
- **12-ft track:** Local +X is travel, starts X=0, ends X=144 in, and rail heads Y=0. Local Z is −29.625 / +29.625 in to the two rails. Place with track center at crossing Z=144; on the crossing's east start X=144, on the west start X=−288. No scaling or vertical offset needed.
- **Animated grade crossing gate:** Grade-centered pedestal; +X arm when down. Its independent `MovingGateArm` is parented under `GateArmPivot`. Clip `Gate_OpenClose` begins open at 82°, reaches horizontal at 1 second and returns open at 2 seconds. The mast and gearbox remain fixed; game logic and collisions are not supplied.
- **Relay cabinet:** Matching stand-alone grade mounted trackside utility asset.

Existing static gate, signal lights and [crossbuck](../road-signs/README.md) can still be used separately. Blender source includes the whole illustrative arrangement and individual editable model scenes.

![Crossing with track extensions and gates](Rail-Crossings-Assembled.jpg)
