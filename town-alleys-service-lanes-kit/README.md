# Alleys & Service Lanes Kit

Original low-poly models for a generic town infrastructure kit. Neither props nor measurements represent verified historical Comanche fixtures.

| Model | Surface | Width × height × depth (m) | Tris |
|---|---|---|---|
| 12-ft Paved Service Alley | ground | 3.658 × 0.152 × 7.315 | 896 |
| 12-ft Gravel Service Alley | ground | 3.658 × 0.152 × 7.315 | 1976 |
| 24-ft Road Alley Mouth | ground | 4.877 × 0.152 × 3.658 | 392 |
| 3-in Service Apron Rise | ground | 3.658 × 0.229 × 2.438 | 248 |
| 6-in Service Apron Rise | ground | 3.658 × 0.305 × 2.438 | 248 |
| 24-ft Shallow Alley Gutter | ground | 0.305 × 0.152 × 7.315 | 256 |

Individual GLBs use meters, +Y up and +Z outward, with exported snap markers. The editable Blender collections are Z-up. Key fits use the ¼ inch grid. Core fit geometry is authoritative; accents, radii and bevels may use half-ticks. Generic reusable profiles, not as-built historic measurements or building-code guidance.

## Fit notes

- Directions: +Y is up, +Z leads into the lane, X is width. Entry seam is Z=0. Level pieces join at Y=0; keep the authored scale.
- Straight runs are exactly 12 ft wide × 24 ft long. The gravel version has shallow worn tracks inside the lane and grade-zero front/rear edges. These are distinct surfaces rather than relabeled copies of a neighborhood street.
- Place the flared mouth origin on the 24-ft road edge, 12 ft laterally from road center. Its road-side entry is 16 ft wide; open any curb across that span. At +8 ft the width is 12 ft, then it continues to +12 ft, where a level run can attach.
- 3-in and 6-in rises are distinct 12 × 8 ft modules: match the exit marker Y to the service apron; no service dock is included.
- Gutter runs on either side; the straight lip is at X=0 and the shallow invert sits down into existing grade. Use a 180-degree rotation and translate to the far seam for the opposite edge.
- No default block collider covers the lane; feed the authored surface or slope to your project collision system, particularly gravel and rises. Generic art dimensions, not verified Comanche site or road standards.

Checked GLB v2 containers, bounds, nonzero triangle area, material alpha, metadata and thumbnail decoding.

![Assembled props](Alleys-Service-Lanes-Assembled.jpg)
