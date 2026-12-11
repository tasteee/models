# Low-Poly Coconut Palm Collection

A low-poly counterpart of the `coconut-palms` collection: the same 9 coconut palm silhouettes (two saplings, three young trees and four mature trees) in green and, for the mature palms, with coconuts. The set has 13 models, built **low-poly**: faceted trunks with few sides, long straight branch segments, flat shading and low-subdivision foliage clumps. Mature trees are roughly a tenth to a quarter of the triangles of the mid-poly `coconut-palms`, and match their heights and spreads.

Each main GLB contains one model, uses meter units, and places its origin on the ground at the base of the trunk. Every model has two lower-detail LODs (`-lod1`, `-lod2`). `catalog.json` indexes the files for the viewer, and `Low-Poly-Coconut-Palms-all-13.jpg` shows the whole set.

Each model has a `<slug>.metadata.json` sidecar with its full asset-kit record (schema v1), next to its GLB and `<slug>.webp` preview. Dimensions in the sidecars are measured from the exported models. Every sidecar is tagged `low-poly` and `claude`. Slugs start with `low-poly-coconut-palm-` so they never clash with the mid-poly assets.

Built procedurally in Blender through the CLI-Anything Blender harness. Bark and each foliage shade use separate named materials so they can be recoloured.
