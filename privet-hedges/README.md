# Privet Hedge Collection

Eight modular privet hedge pieces in two heights (low and tall): straight, corner, end and T piece, clipped flat with softened edges. The set has 8 models, built **low-poly**: faceted foliage clumps, few-sided stems and flat shading. Each main GLB contains one model, uses meter units, and places its origin on the ground at the center of its base. Every model has two lower-detail LODs (`-lod1`, `-lod2`). `catalog.json` indexes the files for the viewer, and `Privet-Hedges-all-8.jpg` shows the whole set.

Each model has a `<slug>.metadata.json` sidecar with its full asset-kit record (schema v1), next to its GLB and `<slug>.webp` preview. Dimensions in the sidecars are measured from the exported models. Every sidecar is tagged `low-poly` and `claude`.

## Placing the pieces

- Pieces sit on a **1.2 m grid** (half a 2.4 m fence panel). Put each piece's origin at a grid cell center; its open ends land exactly on the cell edges.
- In glTF axes: **Straight** runs along X (connects at -X and +X). **Corner** connects at +X and +Z. **T piece** connects at -X, +X and +Z. **End** connects at -X and finishes with a rounded end before the +X edge.
- Rotate pieces only in 90° steps around Y. The leaf surface repeats every 1.2 m and matches at every open edge, so neighbouring pieces meet without a seam.
- Low pieces are 0.9 m tall and 0.6 m deep; tall pieces are 1.8 m tall and 0.85 m deep. Collision is a box in each sidecar.

Built procedurally in Blender through the CLI-Anything Blender harness. Leaves use two named green materials and a darker shaded-base material.
