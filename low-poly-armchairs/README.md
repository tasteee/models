# Low-Poly Armchairs

A low-poly rebuild of the `armchairs` collection: the same ten designs (AC-01 to AC-10) at the same size, footprint and seat height, rebuilt with fewer, cleaner parts. Every piece is closed and joined: arms meet their posts, feet sit under the body, frames are continuous, and nothing floats. The main models are about 532 to 1,612 triangles.

Each main GLB uses meter units, Y up, +Z forward, and a floor-center origin. Every model has two lower-detail LODs (`-lod1`, `-lod2`) rebuilt at lower segment counts, not decimated. Parts are separate nodes (legs and supports, frame, upholstered body, cushions, trim) and each finish is its own named material so it can be recoloured.

Each model has a `<slug>.metadata.json` sidecar with its full record (schema v1), next to its GLB and `<slug>.webp` preview. Seat contact points keep the original ids, measured again on the new models. Every sidecar is tagged `low-poly` and `claude` and lists the original model under `related_asset_ids`. Slugs start with `low-poly-` so they never clash with the originals, which stay as they are.

See the [rendered lineup](Low-Poly-Armchairs-all-10.jpg) or [catalog](catalog.json). Built procedurally in Blender through the CLI-Anything Blender harness.

[Home Interiors checklist](../docs/home-interiors-library.md)
