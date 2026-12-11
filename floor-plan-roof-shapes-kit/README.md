# Shed & Hip Roofs

Three original closed, grade-origin roof meshes: 12×10 ft shed, 24×18 ft rectangular hip, and 12×12 ft square/pyramid hip. All use a 4:12 pitch, 12-inch overhang and 6-inch vertical skin. Each has a metric UV-mapped shingle deck, separate fascia and underside material roles, and actual shared vertices wherever planes meet. No walls, beams, structural validation, collision meshes, or surveyed measurements are baked into the GLBs.

| Model | Wall datum | Notes |
| --- | --- | --- |
| Single-slope shed | Front Y=0 at 99 in; rear Y=120 at 139 in. | Pitch rises in Blender +Y (glTF −Z). |
| Rectangular hip | 99 in along all four walls. | Hip ridge across Blender X at Y=108, X=108–180. |
| Pyramid hip | 99 in along all four walls. | Under-deck apex at (72,72,123) in. |

Do not stretch these GLBs to build different roof pitches or dimensions: run the included Blender-independent [roof geometry generator](roof_geometry.py) with a new footprint, eave height, pitch rise/run, overhang and skin thickness. It accepts and outputs inches; transform vertices to meters before glTF export. The companion Blender scene opens on the illustrated house cutaways and includes independent edit scenes for the roof shapes. The texture is packed in the source.

![The three roof presets on matching reference boxes](Shed-and-Hip-Roof-Shapes-Assembled.jpg)
