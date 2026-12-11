# Winter Building Snow Kit

A low-poly winter overlay collection. Original generic assets, not a reconstruction of historical Comanche weather. No extra physics colliders.

Each individual GLB is a real-scale asset. Transform markers are embedded. Blender Z-up +Y corresponds to glTF Y-up −Z.

| Model | Width × height × depth (m) | Triangles |
|---|---|---|
| 4:12 Cottage Eave Snow | 0.712 × 0.298 × 5.080 | 252 |
| 36-in Soft Sill Snow | 0.914 × 0.050 × 0.112 | 132 |
| 96-in Flat Awning Snow | 2.438 × 0.094 × 0.504 | 180 |
| 48-in Fascia Icicle Run | 1.148 × 0.278 × 0.063 | 720 |

## Placement

- **4:12 Cottage Eave Snow:** 4:12 overlay for the Sage Cottage roof deck. Blender origin at (-0.254, -0.254, 2.5061333) m in the source frame. GLTF origin location is (-0.254, 2.5061333, +0.254) m. Extends along left eave 200 in, away from front, and +X uphill. Rotate 180° around up and attach at the other eave’s rear datum for right hand. No ridge cap collision.
- **36-in Soft Sill Snow:** Anchor at center of finished 36-in sill, against the exterior. The host must project at least 115 mm; snow extends toward -Z without descending into the opening.
- **96-in Flat Awning Snow:** Back-center sits on flat awning top. Fits minimum 96 in wide × 22 in deep. Negative glTF Z points toward outer front. Not for a sloped canopy unless the host plane is suitable.
- **48-in Fascia Icicle Run:** Place fascia-center at underside of eave, -Z faces outside. Starts just below host. 48-in repeat anchors preserve a small end gap. Art only; no ice drop logic or collider.

Do not use these prop surfaces as collision. The existing underlying roof/terrain/structure remains authoritative.

![Assembled props](winter-building-snow-kit-Assembled.jpg)
