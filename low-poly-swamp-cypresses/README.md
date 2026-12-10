# Low-Poly Swamp Cypress Collection

A low-poly counterpart of the `swamp-cypresses` collection: the same 5 swamp cypress silhouettes (two young trees and three mature trees) in plain and hanging-moss versions. The set has 10 models, built **low-poly**: faceted trunks with few sides, long straight branch segments, flat shading and low-subdivision foliage clumps. The mossy versions add a separate Spanish moss mesh to the same tree. Mature trees are roughly a tenth to a quarter of the triangles of the mid-poly `swamp-cypresses`, and match their heights and spreads.

Each main GLB contains one model, uses meter units, and places its origin on the ground at the base of the trunk. Every model has two lower-detail LODs (`-lod1`, `-lod2`). `catalog.json` indexes the files for the viewer, and `Low-Poly-Swamp-Cypresses-all-10.jpg` shows the whole set.

Each model has a `<slug>.metadata.json` sidecar with its full asset-kit record (schema v1), next to its GLB and `<slug>.webp` preview. Dimensions in the sidecars are measured from the exported models. Every sidecar is tagged `low-poly` and `claude`. Slugs start with `low-poly-swamp-cypress-` so they never clash with the mid-poly assets.

Built procedurally in Blender through the CLI-Anything Blender harness. Bark and each foliage shade use separate named materials so they can be recoloured.
