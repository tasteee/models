# Saguaro Collection

Nine saguaro silhouettes: young columns with no, one and two arms, mature plants with two, three and many arms (one in bloom), and old plants that are twisted, drooping or crowded with arms. Old and mature trunks have a corky lower band. The set has 9 models. Each main GLB contains one model, uses meter units, and places its origin on the ground at the base of the plant. Every model has two lower-detail LODs (`-lod1`, `-lod2`). `catalog.json` indexes the files for the viewer, and `Saguaros-all-9.jpg` shows the whole set.

Each model has a `<slug>.metadata.json` sidecar with its full asset-kit record (schema v1), next to its GLB and `<slug>.webp` preview. Dimensions in the sidecars are measured from the exported models.

Built procedurally in Blender through the CLI-Anything Blender harness. Skin, corky base, spines and flowers use separate named materials so they can be recoloured.
