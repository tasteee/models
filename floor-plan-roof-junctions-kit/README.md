# Intersecting Roofs

This grade-origin L-plan **cross-gable roof** unifies the main 24×18 ft envelope and a 10×12 ft flush-east rear wing in one closed topologic shell. The two valleys are edges shared by adjacent roof triangles, not overlapping roof panels or decorative painted lines. The optional two valley liner GLBs use the same house-grade origin and yaw; they float just 0.16 in above the deck by design and do not paint a second coplanar surface.

All coordinates below are inches in Blender axes (+Z up; +Y rear). The exports use meter-scale glTF axes (+Y up; −Z rear).

- Main rectangle: X0–288, Y0–216. Wing: X168–288, Y216–360.
- Both wall-eave datums: Z99. Roof slope: 4:12. Overhang: 12 in. Vertical skin: 6 in.
- Main ridge: Y108, top Z141. Wing ridge: X228, top Z125.
- West valley top seam: (156,228,101) to (228,156,125).
- East valley top seam: (300,228,101) to (228,156,125).

Use the [roof geometry generator](roof_geometry.py) for different equal-pitch flush-east L layouts rather than stretching the reference GLB. The generator accepts inches and emits vertices, faces, assigned material roles, valley polylines and ridge coordinates. Its rear wing must be narrower than the main width and no wider than the main depth. Other footprint topologies and unequal pitches are intentionally not claimed.

The illustrated walls are placement context only. Editable Blender source includes the complete preview, individual roof/liner edit scenes and the packed shingle texture. No gameplay collision, construction certification, or historical house measurements are included.

![Assembled L-plan cross-gable and optional valley liners](Cross-Gable-Junctions-Assembled.jpg)
