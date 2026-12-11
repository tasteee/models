# Low-Poly Barrel Cactus Collection

A low-poly counterpart of the `barrel-cacti` collection: the same 6 shapes, built **low-poly** with fewer ribs and sides, sparse spine clusters and flat shading. The set has 6 models. Each main GLB contains one model, uses meter units, and places its origin on the ground at the base of the plant. Every model has two lower-detail LODs (`-lod1`, `-lod2`). `catalog.json` indexes the files for the viewer, and `Low-Poly-Barrel-Cacti-all-6.jpg` shows the whole set.

Each model has a `<slug>.metadata.json` sidecar with its full asset-kit record (schema v1), next to its GLB and `<slug>.webp` preview. Dimensions in the sidecars are measured from the exported models. Every sidecar is tagged `low-poly` and `claude`. Slugs start with `low-poly-barrel-cactus-` so they never clash with the mid-poly assets.

Built procedurally in Blender through the CLI-Anything Blender harness. Skin, spines, petals, flower centres and fruit use separate named materials so they can be recoloured.
