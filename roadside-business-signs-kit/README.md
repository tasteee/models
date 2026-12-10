# Roadside Business Signs

Five original visual-game assets: double-sided changeable-letter marquee, low masonry monument, three-tenant directory, its separately browsable blank cassette, and a portable two-face A-frame. The samples use generic artwork, not existing businesses or surveyed road placements.

All graphics are on separate textured quads with full 0–1 UVs. Each listed node has its own corresponding material in the GLB. Keep the geometry and set a per-instance image/material; shared materials should be cloned before giving individual copies different artwork.

| Piece | Replaceable geometry |
| --- | --- |
| Changeable-letter marquee | Replace `ChangeableLetters_Front` / `ChangeableLetters_Back`. The top branding areas are `MarqueeHeader_Front` / `MarqueeHeader_Back`. |
| Low monument sign | Replace `MonumentFace_Front`. The masonry and edging stay in place. |
| Directory | Replace `TenantFace_01`, `TenantFace_02`, and `TenantFace_03` independently. The three faces sit parented under `TenantCassette_01` through `TenantCassette_03`. Replace the header through `DirectoryHeader_Front`. |
| Blank directory cassette | For a physical panel swap, hide the corresponding directory `TenantCassette_NN` subtree and place the independent 52 × 10.5 in cassette at `tenant-slot-NN` using `panel-center`. `TenantInsertFace_Front` is its textured quad. |
| A-frame | Replace `AFrameFace_Front` / `AFrameFace_Back`. Both faces read from their own outward side; the open pose is static. |

GLBs use meters, +Y up, +Z front. Ground pivots are at grade; the blank cassette uses its face-center mount. The Blender file opens on an assembled showroom scene and includes a separate edit scene for each asset. Textures are packed. Signs are static; the terrain/road in the image is demonstration geometry, and no game colliders or lights are included.

![Assembled roadside business signs](Roadside-Business-Signs-Assembled.jpg)
