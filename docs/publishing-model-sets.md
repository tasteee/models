# Publish a model set to GitHub

Publish **one flat folder per collection**. Give every model and variant its own GLB, metadata file, and thumbnail, but do not nest each model in another folder. The [Complete Asset Agent Kit](complete-asset-agent-kit.md) still defines the working package layout, art standard, taxonomy, and source metadata.

## 1. Upload the complete collection

For example, `elms/` contains:

```text
elms/
├── catalog.json
├── Elms-all-27.jpg
├── Elms-True-Scale.jpg
├── elm-mature-a-autumn.glb
├── elm-mature-a-autumn.metadata.json
├── elm-mature-a-autumn.webp
├── elm-mature-a-autumn-lod1.glb
├── elm-mature-a-autumn-lod2.glb
└── ...
```

- [ ] Upload one named primary GLB for **every** model and variant. Keep existing slugs, UUIDs, and public GLB URLs stable. Do not substitute a combined GLB or a ZIP.
- [ ] Put each model’s matching `<slug>.metadata.json` and `<slug>.webp` next to its GLB. Metadata includes the stable ID, name and slug, category and subcategories, tags, measured dimensions and bounds, origin, placement rules, actual geometry statistics, files, and applicable optional fields.
- [ ] Upload the full collection contact sheet and any scale-comparison image produced for the set.
- [ ] Upload every applicable lower-detail, collision, animation, texture dependency, attribution or other required supporting file. Use a slug-prefixed filename for model-specific files, and never add a reference to a file that isn’t uploaded. Keep editable sources and original revisions recoverable. Publish editable source when approved as a deliverable; do not include private reference images or draft backups.
- [ ] Upload the set’s `catalog.json`, listing every model once and pointing to its primary GLB, thumbnail, metadata sidecar, and any included lower-detail files. Paths are relative to the collection folder.

## 2. Validate, register, and check it off

- [ ] Validate the working packages with the kit and build the asset index. On export to GitHub, translate the working package’s filenames to the public slug-prefixed names in the sidecar. Validate the public records against [the published sidecar schema](published-asset.schema.json). It uses the kit’s metadata fields, with the filename rules adapted for the flat layout.
- [ ] Verify real-world scale and shared pivots where relevant. Check the actual GitHub files: each catalog and sidecar path must resolve and IDs must match.
- [ ] Add the set to `collections.json` and rebuild the root `catalog.json` with `node scripts/build-catalog.mjs`. Keep earlier collections and viewer URLs intact.
- [ ] Test search and at least one new 3D preview, then check off the verified work in the [Greenery Library](greenery-library.md). Do not mark missing variants complete.
