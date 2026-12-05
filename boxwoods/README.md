# Boxwood collection

Twelve trimmed boxwood topiaries: ball, cube, cone, and spiral, each in small, medium, and large. Every GLB is a standalone shrub with a ground-level pivot, meters, and +Y up. The leaf clusters define the shape; a shrunken dark core inside only stops you seeing through gaps, so there is no smooth solid showing through the foliage. Cubes sit on the ground, the other shapes have a short bark trunk. Every model has two lower-detail LODs (`-lod1`, `-lod2`). `catalog.json` indexes the files for the viewer, and `Boxwoods-all-12.jpg` shows the whole set.

Each model has a `<slug>.metadata.json` sidecar with its full asset-kit record (schema v1), next to its GLB and `<slug>.webp` preview. Dimensions in the sidecars are measured from the exported models. There is no separate collision mesh; collision dimensions are in the sidecars.

Built procedurally in Blender through the CLI-Anything Blender harness. Foliage and bark use separate named materials so they can be recoloured.
