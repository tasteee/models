# Backyard Chores Kit

Generic period-friendly neighborhood game art. Nothing here asserts historical condition, position, or appearance of any particular Comanche home. Contextual turf, paths, wall, and mulch live in the Blender scene only. Standalone GLBs use meters, +Y up, and +Z forward. No gameplay physics or active effects are supplied.

In Blender, the first scene shows the layout. Pick an Edit scene from the scene selector to edit a specific original model collection; edits are reflected in the assembled instances.

## Included

- **Galvanized clothesline T-post** (yard-clothesline-t-post.glb): Reusable T-post with zinc tube, painted crossbar, welded braces and five line eye sockets. Ground at metal/concrete anchor; socket height 2.058 m. Duplicate a second post at 3.60 m spacing along depth and insert the standalone line pack.
- **Five-line clothesline span · 3.60 m** (yard-clothesline-five-line-span.glb): Separate line pack with five mildly sagged cords and small ferrules. Does not duplicate the posts. Origin at the line-height midpoint, not on ground. The two endpoints are 3.60 m apart; match the 5 per-side anchors to the two post eye rows.
- **Folding drying rack · open** (yard-folding-drying-rack.glb): Domestic folding laundry rack in deployed stance with joined drying bars and crossed legs. Separate hinge datums; no animation bundled. Base origin at ground, meters; GLB +Z faces front.
- **Rolling backyard hose reel** (yard-rolling-hose-reel.glb): Tubular steel crank reel with a thick visible hose coil, rolling tires, crank handle and brass tail end. Base origin at ground, meters; GLB +Z faces front.
- **Wall-mounted enamel hose hanger** (yard-wall-enamel-hose-hanger.glb): Compact unloaded house-wall hose saddle with an enamel plate, four simulated mounting fasteners and joined cradle arms. Residential mesh distinct from the existing forecourt wash hanger. Exact rear wall plane at GLB local +Z=0, floor not the datum; depth extends outward +Z. Mount node centered on rear plate.

## Placement and material slots

Use two T-posts spaced 3.60 m along depth, with all corresponding eye positions aligned. Place the line-span origin horizontally between them at 2.058 m above the base. Folding stand hinge and hose reel markers are positioning datums only; no animation baked in. The small unloaded enamel house bracket is a distinct model; the existing commercial lot wash hose hanger is untouched.

Designated named materials support per-instance color overrides in a compatible app. Defaults are visible in the exported GLB; the art pack does not add a game or viewer color picker.

## QA

Checked real bounds, triangle counts, outward-facing 3D parts, named placement anchors, and visual contact at the assembled joins. Solid model components are closed and outward-wound.

![Assembled props](Backyard-Chores-Kit-Assembled.jpg)
