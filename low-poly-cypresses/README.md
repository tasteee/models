# Low-Poly Cypress Collection

Low-poly cypresses for the greenery library: two saplings, three young trees and four mature trees, in evergreen and snowy winter versions. The set has 16 models in the same scheme as the low-poly pines, firs and spruces (sapling, young and mature shapes, with snowy winter versions of the young and mature trees). Italian cypresses are pencil-thin columns; the Leyland shapes are fuller hedge-row cones.

The style is low-poly-ish: faceted trunks with few sides, flat shading and dense foliage clumps packed into columns and cones. Each main GLB contains one model, uses meter units, and places its origin on the ground at the base of the trunk. Every model has two lower-detail LODs (`-lod1`, `-lod2`). `catalog.json` indexes the files for the viewer, and `Low-Poly-Cypresses-all-16.jpg` shows the whole set.

Each model has a `<slug>.metadata.json` sidecar with its full asset-kit record (schema v1), next to its GLB and `<slug>.webp` preview. Dimensions in the sidecars are measured from the exported models. Every sidecar is tagged `low-poly` and `claude`.

Built procedurally in Blender through the CLI-Anything Blender harness. Bark, each foliage shade and snow use separate named materials so they can be recoloured in code (match on the material name).
