# Public Restroom Add-On

Six independent game-scale GLBs for a public restroom. The fixtures are original, generic late-2000s-compatible designs, not an as-built survey or evidence of any particular Comanche building's historical fixtures.

| Asset | Registration |
|---|---|
| Wall urinal | Rear-wall center at bowl centerline; fixture has a rear wall-inlet marker. |
| Urinal privacy divider | Rear-wall center on panel centerline; upper/lower fixtures mark the wall cleats. |
| Fold-down changer | Wall center at the tray hinge height. In the primary GLB the open tray is pose 0. Its named `Changer_OpenClose` clip closes at 1 s and returns to open at 2 s. `TrayHinge` is the moving node: stop angles are 0° and −90° around glTF X. |
| Three-sink vanity | Ground against back wall; each bowl's top-center anchor is named. Nominal top height is 34 in, end-to-end width 95.5 in. |
| Wide wall mirror | Center of backing at wall plane; the exact `MirrorSurface` glTF material is on one UV-mapped two-triangle panel, and the same-named node sets its optical plane. The asset fallback is a flat satin silver-blue surface. Runtime can substitute a planar reflection; leave asset fallback on when disabled. |
| Dual coin dispenser | Wall center; separate labeled product columns, coin slots, and bins for pads and tampons. Decorative only. |

The GLBs use meters, +Y up, +Z forward. No gameplay colliders are baked in. For the changing station, a shallow static wall collider plus a moving tray collider parented to `TrayHinge` is preferable to the full render mesh. Author around these model parts, not as a single large box that blocks the open-space state. The export is cosmetic and any interaction or synchronized collision is implemented by the game.

![Assembled restroom add-on](Public-Restroom-Add-On-Assembled.jpg)

![Changing station closed pose](Changer-Closed.jpg)

![Recessed basin and drain close-up](Vanity-Basin-Detail.jpg)
