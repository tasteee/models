# Main Street Awning Sign Mounts Kit

Generic period-friendly neighborhood game art. Nothing here asserts historical condition, position, or appearance of any particular Comanche home. The backdrop wall, glass, and pavement live in the Blender scene only. Standalone GLBs use meters, +Y up, and +Z forward. No gameplay physics or active effects are supplied.

In Blender, the first scene shows the layout. Pick an Edit scene from the scene selector to edit a specific original model collection; edits are reflected in the assembled instances.

## Included

- **Wall sign-mount rail · 144 in** (mainstreet-sign-mount-rail-144.glb): Low projecting enamel carrier rail with a concealed open rear and unlettered registration area. Takes installed art; duplicates no sign. Center origin in active wall plane, GLB +Z faces street. Exact 144 in width; mount face at +2.50 in depth and the top seat is at +2.50 in height, +2.00 in depth.
- **Modular awning fascia face · 48 in** (mainstreet-awning-fascia-48.glb): Unlettered repeatable molded fascia panel with open concealed rear and decorative inset horizontal reveals. No roof or awning fabric included. Center at wall-facing face, repeat along local X at exactly 48 in. Choose compatible backing before attaching the face.
- **Offset sign mount · 12 in** (mainstreet-offset-sign-mount-12.glb): Compact unlettered metal spacer mount with disconnect-free flanges and hidden open rear. Reuse as an adapter under existing sign art in wider bays. Origin at wall plane center. Artwork front mount datum is +2.50 in depth.
- **Awning knee-bracket decoration** (mainstreet-awning-knee-bracket.glb): Triangular painted bracket with connected diagonal, visual seat under a separate canopy edge, and concealed no-back plate. Wall-plane center origin. Upper pad marker shows visual contact for a separately modeled fascia or shallow cover.
- **Hanging blade-sign mounting arm** (mainstreet-blade-sign-mount-arm.glb): Projecting dark brace with closed hanger eyes for a separately modeled blade sign. No sign face or letter art included. Mount plate center at wall. Near/far eye anchors are provided for separately modeled decorative art.
- **Awning fascia end-return trim** (mainstreet-fascia-end-return.glb): Compact neutral return with rolled outside nose, paint accent and omitted wall-back face. Wall center origin. Move sideways to the fascia edge and align the nose toward the street; no depth mirror required.

## Authored downtown fit

At wall plane Blender Y=0, center the 144 in carrier at (240, 0, 108) inches. It spans shop x168–312 in. The up-facing attachment origin is at (240, −2.00, 110.50) in; the forward art-facing pin is at (240, −2.50, 108) in. GLB uses (X, Z, −Y), with meter units. Place new sign art entirely forward of the rail’s front plane. A full 216 in ACE face is too wide for this 192 in demo bay. Use shorter or blank demo art for that bay, and reserve the existing ACE face for a wider fixture where it fits. No previous canopy or sign was altered or bundled. 

## One-sided wall connection

Each mounting body omits the exact rear-facing polygon at the wall plane. Its single-sided PBR material culls backfaces; all decorative forward parts are individually closed. This removes coincident backs at the intended wall contact plane. The back is deliberately open in a standalone rear inspection; use this kit against its host wall. Front-to-back painting-face offsets are positive out from the wall, not overlays on the shared plane.

The 48 in fascia uses exact left/right seam anchors, and both backing profiles match. Side return and offset sign-mount adapter are independent assets; no horizontal awning or existing sign artwork is included.
Designated named materials support per-instance color overrides in a compatible app. Defaults are visible in the exported GLB; the art pack does not add a game or viewer color picker.

## QA

Checked real bounds, triangle counts, outward-facing 3D parts, named placement anchors, and visual contact at the assembled joins. Forward components are closed and outward-wound. The one open surface omitted from each main carrier lies wholly in the concealed wall plane and has no coplanar rendered wall faces.

![Assembled props](Main-Street-Awning-Sign-Mounts-Kit-Assembled.jpg)
