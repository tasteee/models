# Garage Frontage

Five original low-poly props built to a game-scale **proposed one-car opening** of 108 in wide × 84 in high (9 ft × 7 ft). Neither a shared current garage profile nor compatibility with the game checkout was verified. This kit is sized and tested against its independent architectural mockup only.

- A four-section overhead door with a single GLB animation clip, **Garage_OpenHoldClose**. It starts closed, reaches fully open at **2.5 s**, holds to **3.0 s**, and ends closed at **5.5 s**. Each of **GarageSection_01** through **GarageSection_04** has separate translation and rotation animation and its own render mesh. Each section retains editable individual source parts in Blender.
- The wall-depth jamb/header, paired overhead tracks with roll-up elbow, and separate jamb side/head seals all register to the **same sill origin**. The narrow bottom seal is part of the bottom moving section, leaving no rigid threshold strip.
- The wall keypad is an independent visual prop. There is no functional lock, access mechanism, recorded code, or interaction system.

## Fit

Place the four common-origin assets at the opening’s horizontal midpoint and floor level, with +Z facing the street. Use the exterior wall face at Z=0, wall body behind it, and a 6-inch nominal reveal. Author the trim pocket area around the structural opening or allow trim overlap: the visible clear aperture remains 108 × 84 in. Reserve **116 in free interior span, 102 in headroom and 112 in back depth** for the two rails, ceiling hangers, and motion. The fully open panel has a measured underside no lower than 94.51 in within the independent test fixture.

GLB coordinates are meters, +Y up. Artwork and motion are supplied; gameplay collision is deliberate game-side work. If needed, use four proxy collision boxes parented to the moving section nodes and stable track/wall collision separately. Open art does not mean an existing controller or collision profile was updated.

![Closed street-facing garage mockup](Garage-Frontage-Assembled.jpg)

![Real section bend on the way up](Garage-Door-Transition.jpg)

![Overhead door open and out of the opening](Garage-Door-Open.jpg)
