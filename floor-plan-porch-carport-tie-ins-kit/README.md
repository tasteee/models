# Porch and Carport Tie ins Kit

Generic period-friendly neighborhood game art. Nothing here asserts historical condition, position, or appearance of any particular Comanche home. The backdrop wall, floor and lawn live in the Blender scene only. Standalone GLBs use meters, +Y up, and +Z forward. No gameplay physics or active effects are supplied.

In Blender, the first scene shows the layout. Pick an Edit scene from the scene selector to edit a specific original model collection; edits are reflected in the assembled instances.

## Included

- **Shallow shed porch roof · 76 in** (porch-shallow-shed-roof-76.glb): Decorative shallow porch cover with embedded spruce shingle finish, ivory trim, soffit, and beam-seat docks. GLB origin at wall center, height datum at rear underside, +Z forward. 76 in width, 48 in projection, 6 in roof fall. Dock post seats at ±30 in local X, +42 in local Z, −10 in relative height.
- **Eighty-inch porch seat post** (porch-eighty-inch-seat-post.glb): Short square post for the included decorative cover with painted head and plinth trim; does not resize the previous 96 in Porch Builders post. Ground-origin. Exact seat elevation is 80 in (2.032 m) over the base.
- **Painted porch ledger trim · 76 in** (porch-painted-ledger-trim-76.glb): Ivory face trim with a molded lower edge and subtle metal artwork. Use at a blank visual wall junction; it is not a rated ledger. Back wall plane GLB z=0, front +Z. Anchor at center of trim line. Do not stack onto an already-integrated porch ledger.
- **Reversible sloped eave return · 48 in** (porch-sloped-eave-return-48.glb): Painted decorative left/right eave-side return with shallow profile for the 48 in projection. Origin at rear underside datum; 48 in projection with 6 in fall. Can be shifted laterally on either roof side without yaw. Not needed on the included roof with integral eave trim.
- **Porch wall flashing seam · 76 in** (porch-wall-flashing-seam-76.glb): Thin stylized wall/roof seam cover in muted zinc with a visible mitred fold; purely game artwork. Back wall plane GLB z=0 and origin at seam fold. Mounting notes are for game art only.
- **Porch / carport wall-beam seat** (porch-carport-wall-beam-seat.glb): Separate compact wall bracket mesh for architectural dressing at a timber or metal visual transition. Mount at back-wall plane. Origin marks a nominal beam underside datum. Not designed as a real structural fitting.

## Authored example fit

On a facade in the Blender plane Y=0, place the shallow cover at (228, 0, 90) inches. It spans X=190–266 in and projects 48 in out from the facade (negative Y in Blender). Its two provided 80-inch posts are placed at (198, −42, 0) and (258, −42, 0) inches. Its drop at the eave is 6 in; independent seat pins touch the post cap exactly. GLB +Y is vertical and +Z points out from the facade. Use root-porch-fit-proof.json to reproduce the proof in meters. If importing the short shell cover, do not overlay the separate ledger or return trim on its already-integrated faces.

The existing 96-inch modular Porch Builders posts, wall/rail system and standalone carport remain separate and unchanged. The seat post here is an independent 80-inch decorative fit, not a resized historical asset or an interchangeable load-bearing part.

## Artwork scope

The stand-alone flashing, ledger trim, roof return and beam seat are decorative connector meshes. They lack real construction rating, fastening specifications or requested gameplay collision. Embodied finish maps are packed game-art materials; swappable finish support is separate in the game.
Designated named materials support per-instance color overrides in a compatible app. Defaults are visible in the exported GLB; the art pack does not add a game or viewer color picker.

## QA

Checked real bounds, triangle counts, outward-facing 3D parts, named placement anchors, and visual contact at the assembled joins. Solid model components are closed and outward-wound.

![Assembled props](Porch-and-Carport-Tie-ins-Kit-Assembled.jpg)
