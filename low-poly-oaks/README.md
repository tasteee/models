# Low-Poly Oak Collection

A low-poly counterpart of the `oaks` collection: the same nine oak silhouettes (two saplings, three young trees, four mature trees) in green summer leaf, autumn color and bare winter. The set has 27 models, built **low-poly**: faceted trunks with few sides, long straight branch segments, flat shading and low-subdivision foliage clumps. Mature trees are about 2,000 to 4,000 triangles, roughly half the mid-poly oaks. Winter trees carry an extra layer of fine twigs so the bare crown still reads.

Each main GLB contains one model, uses meter units, and places its origin on the ground at the base of the trunk. Every model has two lower-detail LODs (`-lod1`, `-lod2`). `catalog.json` indexes the files for the viewer, and `Low-Poly-Oaks-all-27.jpg` shows the whole set.

Each model has a `<slug>.metadata.json` sidecar with its full asset-kit record (schema v1), next to its GLB and `<slug>.webp` preview. Dimensions in the sidecars are measured from the exported models. Every sidecar is tagged `low-poly` and `claude`. Slugs start with `low-poly-oak-` so they never clash with the mid-poly `oak-` assets.

Built procedurally in Blender through the CLI-Anything Blender harness. Bark and each foliage shade use separate named materials so they can be recoloured.
