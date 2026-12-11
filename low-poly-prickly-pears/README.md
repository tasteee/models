# Low-Poly Prickly Pear Collection

A low-poly counterpart of the `prickly-pears` collection: the same 9 shapes, built **low-poly** with fewer ribs and sides, sparse spine clusters and flat shading. The set has 9 models. Each main GLB contains one model, uses meter units, and places its origin on the ground at the base of the plant. Every model has two lower-detail LODs (`-lod1`, `-lod2`). `catalog.json` indexes the files for the viewer, and `Low-Poly-Prickly-Pears-all-9.jpg` shows the whole set.

Each model has a `<slug>.metadata.json` sidecar with its full asset-kit record (schema v1), next to its GLB and `<slug>.webp` preview. Dimensions in the sidecars are measured from the exported models. Every sidecar is tagged `low-poly` and `claude`. Slugs start with `low-poly-prickly-pear-` so they never clash with the mid-poly assets.

Built procedurally in Blender through the CLI-Anything Blender harness. Pads (three greens), spines, petals, flower centres and fruit use separate named materials so they can be recoloured.
