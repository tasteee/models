# Publish a model set to GitHub

A set is not complete until its individual model files, gallery, catalog and full asset packages are published and verified in this repository. Use the [Complete Asset Agent Kit](complete-asset-agent-kit.md) for the schema, taxonomy, art direction and validator.

## 1. Publish the collection folder

Use the name of the set for the folder, such as `elms/`.

- [ ] Upload **one named GLB for every model and variant**, not a single combined GLB or only a ZIP. Keep names and paths stable, such as `elms/elm-mature-a-autumn.glb`.
- [ ] Upload the per-model thumbnails as WebP files beside the GLBs, plus the rendered collection contact sheet, such as `elms/Elms-all-27.jpg`. Add a scale-comparison image when it was produced for the set.
- [ ] Upload the collection’s `catalog.json`. List every variant exactly once using its stable ID and slug. Model, thumbnail and included level-of-detail paths must resolve within the collection.
- [ ] Upload all lower-detail GLBs and other supporting exports used by that collection’s catalog. Keep existing model and thumbnail URLs working.

## 2. Publish one canonical package per model

For each catalog entry, publish the matching kit-compatible package at `assets/<slug>/`. The package can reuse the same Git blobs as the collection folder; it must not introduce a different version of the model.

- [ ] `model.glb` is the self-contained primary model in meters, with the correct axis convention and placement pivot.
- [ ] `thumbnail.webp` is the model’s own thumbnail.
- [ ] `metadata.json` passes the kit schema. Include the UUID, slug, name, description, category and subcategories, tags, measured dimensions and bounds, origin, placement, exported geometry statistics, file references, and any applicable variants, parts, materials, collision or licensing details.
- [ ] Include the files that the package actually needs: provided `lod/` exports, applicable collision or animation files, required rendering dependencies, supporting previews, and license or attribution files where applicable. Resolve every file reference within that asset folder. Do not fabricate unavailable files or capabilities.
- [ ] Preserve editable sources and prior revisions. Include source files when they are part of the approved public deliverable; keep private references and draft backups out of the public repo.

## 3. Verify and register the set

- [ ] Run the kit validator and build the asset index. Inspect the renders, check real-world size and pivots, and verify the exported files and previews.
- [ ] After the files are on GitHub, verify all catalog and metadata paths and preserve existing IDs. Add the collection to `collections.json` and rebuild the root `catalog.json` with `node scripts/build-catalog.mjs`.
- [ ] Check that search and the 3D viewer can find and open models from the new set. Then check off the verified variants and collection in the [Greenery Library](greenery-library.md), if applicable.
