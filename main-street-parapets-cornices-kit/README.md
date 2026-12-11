# Parapets & Cornices

Six period-compatible, low-poly storefront rim modules. The molded coping and brick corbels are modeled geometry, not painted outlines. They are illustrative scene art, not construction specifications.

| Part | Placement |
| --- | --- |
| 24- and 48-inch masonry parapet runs | Same cross-section. +X is run direction, +Y roomward, roof rim Z=0 in Blender axes. Exact splice pitches of 24 and 48 inches. |
| Stepped center crest | 48-inch interchangeable run; 22-inch top at both ends and 36-inch top on center. |
| Square corner | One assembly owns the miter and 12 inches along each leg from the outside corner. Butt-cut the adjoining straight runs at its `splice-x` and `splice-y` nodes; do not overlap cap ends. |
| Clipped corner | Self-contained diagonal with its two mitered transitions. Its local opening follows (192,0)–(240,48) inches and the whole part includes 12-inch tails. This shares the exact footprint origin of the [clipped roof deck](../main-street-low-slope-roofs-kit/README.md). Start or end adjoining coping at (180,0) and (240,60), not on the diagonal corners. |
| Open scupper bay | 24-inch interchangeable run. Its passage is open all the way through; the galvanized spout points out of the façade. Scupper geometry is an overflow visual, not a water simulation. |

The full Blender file has each module in an isolated editing scene along with the preview assembly and its packed brick texture. GLBs have +Y up and meters for linear units. The authored root roof and walls should be supplied by the assembler; this folder only adds the coping and related pieces.

![Parapet and cornice lineup](Parapets-and-Cornices-Assembled.jpg)
