# Winter Park Details

Original game-art overlays and props for an illustrative winter town. Meters, glTF +Y up and +Z forward. No new collision, historical claim, or automatic visual effects. Keep the host assets intact.

| Model | Triangles | Fit |
|---|---:|---|
| Pavilion eave frost and icicles | 572 | Eave beam-top center. Fits straight 6.37 m × 0.17 m beam. Prior civic fixture position Blender (-0.4,-2.28,2.304), GLB (-0.4,2.304,2.28); icicles hang on GLB +Z exterior. |
| Snowpack for park picnic table | 708 | Place at exact same origin and yaw as park-fixed-overhang-picnic-table. Tabletop and seat heights derive from the host planks. |
| Winter trailhead map with amber lamp | 1027 | Ground datum; +Z GLB is front. Lamp emitter GLB (0,1.697,0.251) points at aim (0,1.43,0.105); switch Trail light - warm emissive material with any game light. Light/controller not embedded. |
| Patchy snow around pavilion post | 1184 | Ground datum at center of open base; aligns around a post up to 0.13 m square. |

## Checked

Static GLB probes cover the original picnic table, eave beam height, and open footing around a pavilion post. The assembled Blender scene contains a preview-only lamp; the standalone sign has a named emissive material and emitter/aim locators, not runtime illumination.

[Static placement evidence](fit-proof.json)

The editable Blender file has an assembly, edit scenes for each asset, and isolated preview scenes. The scene-only context is not part of any GLB.

![Placement proof](Winter-Park-Details-Assembled.jpg)
