# Low-Slope Roofs

Four single-mesh reference decks and one standalone rooftop drain insert. Every deck has a high shared perimeter datum, one continuous lower-sloped membrane plane assembly, and a real square cutout instead of a closed dark texture. The optional physical grate sits inside the throat mouth with spaces between the bars. No drainage simulation, collision geometry, or construction certification is provided.

Each GLB origin is **high front-left rim**, not grade. In Blender terms, +X is width, +Y is depth and Z=0 is the local rim. Translate to the desired wall top. GLTF is in meters with +Y up and −Z rear.

| Width × depth, in | Shape | Highest rim position in the three-unit demo |
| --- | --- | --- |
| 144 × 360 | Rectangle | X0/Z132 in |
| 192 × 360 | Rectangle | X144/Z258 in |
| 240 × 360 | Rectangle | General-purpose alternate |
| 240 × 360 | 48-inch clipped southeast corner | X336/Z156 in |

The clipped variant has the exact polygon segment (192,0)→(240,48), preserving Z=0 along the diagonal and not extending into the dropped southeast triangle. Use the [matched coping module](../main-street-parapets-cornices-kit/README.md) with the same origin and rotation. All drain cores are 8×8 inches; place the 12-inch grate model at the selected `drain-seat` using its own `drain-center`.

For alternate widths, lengths, or clip sizes use the original [Blender-independent roof generator](main_street_roof_geometry.py), which produces exact indexed geometry and drain anchors in inches. Do not stretch the reference GLBs, because that also changes the drain fit and pitch. The editable Blender source contains the packed membrane texture and independent edit scenes; opaque backing blocks in the preview do not ship as roof parts.

![Low-slope storefront roof variants](Low-Slope-Roofs-Assembled.jpg)
