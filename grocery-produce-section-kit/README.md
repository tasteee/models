# Grocery Produce Kit

Generic period-friendly grocery game art. Nothing here asserts the original furnishings, locations or brands of a specific Comanche store. Contextual aisle floor and counters live in the Blender scene only. Standalone GLBs use meters, +Y up, and +Z forward. No gameplay physics or active effects are supplied.

In Blender, the first scene shows the layout. Pick an Edit scene from the scene selector to edit a specific original model collection; edits are reflected in the assembled instances.

## Included

- **Slanted twin produce bin** (produce-slanted-twin-bin.glb): Warm wood 1.20 m market island bay with two tilted insert surfaces, center divider and shelf price rail. Floor dock; side markers mark 1.20 m repeated bay spacing. Two front-biased insert nodes carry the 16.9° shelf pitch.
- **Misted greens produce display** (produce-misted-greens-display.glb): Powder-coated chilled greens deck with folded leafy bunches, rear plenum, chrome misting pipe and six static nozzles. Floor mount. Named mist-strip hook is centered just below the nozzles. Emit downward in GLB local −Y; no particles included.
- **Analog produce weighing scale** (produce-analog-weighing-scale.glb): Vintage green dial-body produce scale with shallow formed weighing pan and analog dial detail. Countertop base datum. Pan-top and needle-pivot markers provided; needle is not preanimated.
- **Produce roll bag stand** (produce-roll-bag-dispenser-stand.glb): Floor-standing loop handle and yoke with pale bag roll, perforation-style tear bar and a short bag leader. Bottom center datum, meters; +Z in GLB faces the shopper.
- **Mixed fruit crate insert** (produce-fruit-crate-tray-insert.glb): Individual molded green crate insert filled with apples and oranges, sized for the slanted bin rather than merged with it. Tray-fit root at crate underside; footprint approximately 0.44 × 0.33 m. Duplicate with either produce-bin insert node.

## Placement and mist hook

Repeat bin centers exactly 1.20 m apart along X. Seat the mixed fruit crate on either fruit-tray marker using its complete transform, including the pitch. The GLB empty with the final name segment mist-strip is at (0, 1.462, −0.154) m. It exposes six manual nozzle positions through the evenly spaced static nozzle bodies; emit locally along −Y. Use a line-emitter or derive the six spawn positions; the material does not animate and no particle system is bundled.

## QA

Checked real bounds, triangle counts, outward-facing 3D parts, named placement anchors, and visual contact at the assembled joins. Thin lettering and folded produce leaf surfaces are deliberately open graphics; solid components are closed.

![Assembled props](Grocery-Produce-Kit-Assembled.jpg)
