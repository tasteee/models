# Low-Poly Banyan Collection

A low-poly counterpart of the `banyans` collection: the same 5 banyan silhouettes (two young trees and three mature trees) in green leaf. The set has 5 models, built **low-poly**: faceted trunks with few sides, long straight branch segments, flat shading and low-subdivision foliage clumps. Mature trees are roughly a tenth to a quarter of the triangles of the mid-poly `banyans`, and match their heights and spreads.

Each main GLB contains one model, uses meter units, and places its origin on the ground at the base of the trunk. Every model has two lower-detail LODs (`-lod1`, `-lod2`). `catalog.json` indexes the files for the viewer, and `Low-Poly-Banyans-all-5.jpg` shows the whole set.

Each model has a `<slug>.metadata.json` sidecar with its full asset-kit record (schema v1), next to its GLB and `<slug>.webp` preview. Dimensions in the sidecars are measured from the exported models. Every sidecar is tagged `low-poly` and `claude`. Slugs start with `low-poly-banyan-` so they never clash with the mid-poly assets.

Built procedurally in Blender through the CLI-Anything Blender harness. Bark and each foliage shade use separate named materials so they can be recoloured.
