# Storefront Floors & Mezzanines Kit

Original low-poly models for a generic commercial main-street building kit. Neither props nor measurements represent verified historical Comanche fixtures.

| Model | Surface | Width × height × depth (m) | Tris |
|---|---|---|---|
| 12-ft Commercial Service Floor | floor | 3.658 × 0.152 × 9.144 | 444 |
| 16-ft Commercial Sales Floor | floor | 4.877 × 0.152 × 9.144 | 572 |
| 20-ft Commercial Sealed Floor | floor | 6.096 × 0.152 × 9.144 | 136 |
| 16-ft Shop Mezzanine Deck | floor | 4.877 × 0.152 × 4.877 | 160 |
| Three-Sided Mezzanine Stair Guard | floor | 1.315 × 1.069 × 3.556 | 2144 |
| 8-ft Mezzanine Fascia Band | floor | 2.438 × 0.152 × 0.012 | 216 |

Individual GLBs use meters, +Y up and +Z outward, with exported snap markers. The editable Blender collections are Z-up. Key fits use the ¼ inch grid. Core fit geometry is authoritative; accents, radii and bevels may use half-ticks. Generic reusable profiles, not as-built historic measurements or building-code guidance.

## Fit notes

- Storefront axis: local X across width, Y up, and −Z toward the back. Origin is facade center at story grade. Every main floor is 360 in deep and a single 6 in slab, with its finished surface exactly Y=0.
- Partial upper floor: X = ±96 in; Z = −360 to −168 in; Y = 102 to 108 in. The front 14 ft of the base store remains open to full height.
- Stair: the real opening is 44 × 135 in. The straight 42 in, 9 ft flight from the floor-plan kit aligns when translated +48 in X, −324 in Z, with Y at grade. The 36 in high side landing is solid. Clearance is verified against this modeled stair, not a building-code statement.
- Guard: use the identical story-grade transform as deck; no separate height adjustment. The high-side exit is open. Fascia: two copies with X offsets ±48 in both already at correct floor-edge height. Use separate collision for real paths; never a solid collider over the void.

Checked GLB v2 containers, bounds, nonzero triangle area, material alpha, metadata and thumbnail decoding.

![Assembled props](Storefront-Floors-Mezzanines-Assembled.jpg)
