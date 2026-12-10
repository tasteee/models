# Patios and Cookouts Kit

Generic period-friendly neighborhood game art. Nothing here asserts historical condition, position, or appearance of any particular Comanche home. Contextual lawn, pads and ground live in the Blender scene only. Standalone GLBs use meters, +Y up, and +Z forward. No gameplay physics or active effects are supplied.

In Blender, the first scene shows the layout. Pick an Edit scene from the scene selector to edit a specific original model collection; edits are reflected in the assembled instances.

## Included

- **Rolling propane patio grill** (patio-rolling-propane-grill.glb): Two-door backyard grill with satin dome, four knobs, side work shelves and clearly separate hinge datum. No fire or working gas simulation. Floor origin; hood axle and both work surfaces have positioning nodes.
- **Charcoal kettle grill** (patio-charcoal-kettle-grill.glb): Rounded enamel charcoal kettle with domed lid, stable three-leg frame, pair of rollers and visible vent details. Distinct from the park pedestal grill. Floor origin; separate dome lift and axle datums.
- **Slatted patio prep cart** (patio-rolling-prep-cart.glb): Painted rolling hardwood prep cart with lower shelf, diagonal brackets, and steering handle. Bottom origin at floor in meters; GLB +Z faces front.
- **Weighted patio umbrella stand** (patio-umbrella-stand.glb): Low cast-iron deck base with open steel socket and separate clamp knob. Set bottom center on floor. Open socket accepts a visually compatible pole: nominal 56 mm bore, do not assume real product certification.
- **Patio paver border · 1.20 m** (patio-paver-border.glb): Six earth-tone molded paver units on a thin bedding strip. Exact 1.20 m repeat spacing at both end anchors. Origin at floor. Repeat centers along local X at 1.20 m spacing.

## Patio fit notes

Repeat paver-border centers exactly 1.20 m along local X. Umbrella stand includes a shaft stop and open 56 mm nominal-diameter socket geometry; this is a game fit note, not a product specification. The propane lid and kettle dome are distinct render meshes with locating nodes. No gas/fire simulation or lid animation is baked in.

Designated named materials support per-instance color overrides in a compatible app. Defaults are visible in the exported GLB; the art pack does not add a game or viewer color picker.

## QA

Checked real bounds, triangle counts, outward-facing 3D parts, named placement anchors, and visual contact at the assembled joins. Solid model components are closed and outward-wound.

![Assembled props](Patios-and-Cookouts-Kit-Assembled.jpg)
