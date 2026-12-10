# Store Interior Kit

Six low-poly fixtures for small shops: checkout counter, cash register, double-sided aisle shelf, shelf endcap, two-door drink cooler, and wire snack rack. The sample layout is illustrative, not a measurement of a particular store. Merchandise is separate.

- The GLBs are in meters, +Y up and +Z front. Place five fixtures at floor level; the register sits at the counter's 36 in `register-mount` anchor. Rotate the register for whichever side you want to face.
- Snap 48 in gondola bays end to end using the bay anchors. Rotate the endcap to face outward and align its rear anchor to the last bay. Shelves include named stock placement anchors.
- The cooler's glass is transparent and stationary. There are no door animations or refrigeration lights. The five larger fixtures include simple bounding-box colliders in metadata; the register is visual only.
- The included layout fixture and standalone Rapier test check a 45 cm capsule from the entrance to the cooler, to checkout, and back out. This does not modify or test the actual game.
- All six primary meshes have the exact `low-poly` tag. Any future close or distant variant remains a separate concern.
