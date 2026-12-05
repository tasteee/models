# Tasteee Models

A standalone version of the Roomie Models view. Search by model name, category, description, tags, aliases, and other metadata such as materials and colors. Words can match across fields, so a query like `emergency pumper red` finds the red fire truck. Use personal lists and sorting to organize the grid. Click a thumbnail to orbit, zoom, reset, and inspect the GLB. Lists and favorites are stored locally in the current browser; they do not change the GitHub collection.

## Run
```sh
npm ci
npm run dev
npm run build
```

Svelte 5, Vite, the same Zest release as Roomie, and an on-demand GLB viewer. The app defaults to the public repository's `catalog.json` (all published collections); set `VITE_CATALOG_URL` to use another compatible catalog. Relative model and thumbnail paths are resolved against that catalog URL. No API token or back end is required. Use HTTPS for hosting; the Vite build can be hosted from any static subdirectory. Preview assets are lazy-loaded; full GLBs load only on open.

The scope is the Models view. Room importing, VOX deduplication and the Roomie sandbox are not included.

To refresh the combined catalog after a collection changes, run `node scripts/build-catalog.mjs` and commit the generated root `catalog.json`. This also refreshes each model's `searchText` from its metadata file. Custom catalogs can include this field or supply searchable metadata such as `description`, `category`, and `tags` directly on each asset. To add a new collection, append its folder name to `collections.json` before rebuilding. Per-collection catalogs remain available in their own folders.

## Asset production references

- [Mid-poly art reference gallery](docs/art-references/README.md): indoor and outdoor style studies, with the original art-direction board and notes on what to carry forward.
- [Complete Asset Agent Kit](docs/complete-asset-agent-kit.md): standards, schema, taxonomy, examples and validation scripts.
- [Greenery Library checklist](docs/greenery-library.md): every planned collection and variant, with completed work checked off. Update it in the same commit that adds a verified collection to the viewer catalog.

- [Publishing model sets](docs/publishing-model-sets.md): collection folders, canonical asset packages, and verification.
- Individual models use one GLB, thumbnail, and full metadata sidecar in their collection folder.
