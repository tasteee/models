# Power Poles & Overhead Lines

Four connected low-poly infrastructure assets on a decorative street grid. This kit is independent of the existing utility pole and site connector assets. It depicts generic visual scenery, not surveyed electrical infrastructure or an installation, clearance, or capacity specification.

| Asset | Triangles | Placement |
|---|---:|---|
| 48-foot-grid straight timber power pole | 1372 | Ground-centered; run the matching span in either X direction, with wire center points at Y=25 ft and Z=−2.5, 0, +2.5 ft. |
| 48-foot-grid timber power corner pole | 2144 | Incoming from −X; rotate a new span −90° around GLB +Y to leave toward +Z. Center pickup is shared. Equal 25-ft height across all seats. |
| 48-foot three-line sagging span | 804 | Place at one pole ground origin. Orient +X to the next pole center; everything on same grade. Wire ends bury slightly in matching saddles. Not a rated utility clearance. |
| Standalone pole-mounted transformer accessory | 1056 | Align pole-interface with transformer-mount at Y=251 in and Z=5.54 in from pole ground origin. This kit houses no simulation. |

![Assembly overview](Power-Line-Grid-Assembled.jpg)

## Snapping

GLB meters, +Y up. In a flat-grade assembly, place the straight pole centered at its ground datum and the line span at that same location. Place the next pole exactly 48 ft or 14.6304 m along +X. The three visual conductor centerlines join at 25 ft (7.62 m) height and have Z offsets of −2.5, 0, and +2.5 ft (−0.762, 0, and +0.762 m). Every end sits inside matching clamp geometry rather than floating short of it.

The corner pole accepts the previous +X run as it arrives from −X. At the corner place a new span with yaw −90° around +Y so its length continues down +Z. Its start seat offsets become +X, center, and −X respectively. Use corresponding yaw for the far straight pole. A pair of local jumpers occupies the dual corner seats. The center saddle is shared. These exact compatible pieces are intended for same-grade assembly; differing ground heights require a separately authored transition.

The can accessory does not contain cables. Fasten its visual pole-interface locator to transformer-mount at the authored pole offset; never scale the line span to fit unrelated poles. None of the fixtures carries collision or electrical behavior.

The editable Blender source carries the snapped arrangement and a separate edit scene for all source asset pieces.
