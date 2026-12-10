# Gutters & Runoff

Seven original, low-poly eave-drainage modules. The painted K-style trough is open and uses the same section across the inline and corner modules. No water simulation, model collision, surveyed dimensions, or engineering approval is implied.

| Piece | Placement, inches in glTF local axes |
| --- | --- |
| Straight gutter | From left `inlet` to `outlet`, +120 on X. Origin is top back rim. |
| Inside turn | Entry +X. Outlet at (12, 0, +12), yaw −90°; 12-inch radius along the fascia datum. |
| Outside turn | Entry +X. Outlet at (12, 0, −12), yaw +90°; same radius. |
| Reversible cap | Match `cap-back-rim` to either cutoff; keep the installed gutter yaw because the cap itself is symmetric along X. |
| Outlet bridge | Inline 12-inch spacer with an open drain; `leader-seat` is (6, −4.25, +2.70). |
| Offset elbow | Match inlet to the outlet bridge. Its `leader-top` is −4.75 in Y and −0.45 in Z from the inlet. |
| Splash block | Grade at upstream edge, +Z downhill. Its `shoe-center` is (0, 2.20, 1.30). |

## Reuse the existing rectangular leader

The original [Rectangular downspout • 8 ft](../storefront-details-kit/shop-detail-downspout-8ft.glb) is reused, not re-exported. To make one ground-to-eave setup, place it at finished grade at wall X along the façade and Z=0; set the gutter datum to Y=105 inches. Put the outlet origin at X−6, Y=105, Z=0, and the elbow origin at X, Y=100.75, Z=2.70. The elbow lands exactly at the original `gutter_top` node (X, 96, 2.25). Place the splash block's origin at X, 0, 8.75 so its shoe anchor reaches the original `outlet` (X, 2.20, 10.05). For a rotated façade, rotate this whole set around +Y before translating.

GLBs export meters, +Y up, +Z out from the façade. The Blender source opens on the assembled façade and includes an individual edit scene for each new asset. The scene's backdrop and reused downspout aren't duplicates in this collection.

![Assembled gutters and drainage](Gutters-and-Runoff-Assembled.jpg)
