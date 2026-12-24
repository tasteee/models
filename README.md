# Tasteee Models

**6,196 free low- to mid-poly 3D models in GLB format, in 675 collections, each with a thumbnail and a full metadata sidecar.**

**[Browse the library →](https://tasteee.github.io/models/)**

Trees, cacti and flowers; furniture and appliances; storefronts, doors, windows and whole building shells; vehicles, signage, tools, toys, holiday decor and more, built for games, scenes and world-building. Every model is AI-generated (by Claude, ChatGPT or Muse), measured in real-world meters, and placed with a sensible origin so it drops straight into a scene.

## At a glance

| | |
|---|---|
| Models | 6,196 primary GLBs (14,000+ GLB files counting LODs) |
| Collections | 675 folders, one per set |
| Categories | 26, led by vegetation (1,392), furniture (987), architecture (701), infrastructure (480) and decoration (384) |
| LODs | 3,849 models ship `-lod1` and `-lod2` versions |
| Style | Stylized low-poly (most models) and mid-poly; median about 5,300 triangles |
| Units | Meters, +Y up, right-handed |
| Editable sources | 260 `.blend` files in [`blender-sources/`](blender-sources/) |

## Browse and search

The [viewer](https://tasteee.github.io/models/) searches every model by name, category, description, tags, aliases, materials and colors. Words can match across fields, so `emergency pumper red` finds the red fire truck.

- Filter by category, tag, or the AI that made it (Claude, GPT, Muse).
- Sort by date added, name, height or triangle count.
- Click a thumbnail to orbit, zoom and inspect the GLB.
- Save favorites and personal lists. They live in your browser only and never change the repo.

## Use a model

Each collection is one flat folder. Every model has three files side by side:

```text
acacias/
├── acacia-mature-a-green.glb             # the model
├── acacia-mature-a-green-lod1.glb        # lower detail (when available)
├── acacia-mature-a-green-lod2.glb        # lowest detail (when available)
├── acacia-mature-a-green.webp            # thumbnail
├── acacia-mature-a-green.metadata.json   # full metadata
├── catalog.json                          # this collection's index
└── README.md                             # what's in the set
```

Download a single file from GitHub, or load it straight from its raw URL:

```text
https://raw.githubusercontent.com/tasteee/models/main/acacias/acacia-mature-a-green.glb
```

The whole repo is about 1.8 GB on GitHub. To grab just one collection:

```sh
git clone --filter=blob:none --sparse https://github.com/tasteee/models.git
cd models
git sparse-checkout set acacias
```

## Metadata

Every `<slug>.metadata.json` follows [the published sidecar schema](docs/published-asset.schema.json). Fields include:

- Stable `id` (UUID), `name`, `slug`, `description`, `aliases`
- `category`, `subcategories`, `tags`, `style`
- Measured `dimensions` and `bounds` in meters, `origin`, `coordinate_system`
- `geometry` and `performance` stats, `lods`, `collision`
- `materials`, `colors`, named `material_slots` and `customization` presets for recoloring
- `placement`, `navigation`, `physics`, `environment` and `context` hints
- `provenance`, `license`, `revision` and `date_added`

The root [`catalog.json`](catalog.json) indexes every model in one file (paths, thumbnails, LODs, dimensions, triangles, tags and a `searchText` field). Each collection also has its own `catalog.json`. The taxonomy is described in [docs/model-library-taxonomy.md](docs/model-library-taxonomy.md).

## Run the viewer locally

```sh
npm ci
npm run dev
npm run build
```

Built with Svelte 5, Vite, Zest (`@tasteee/zest`) and an on-demand GLB viewer (`@google/model-viewer`). It reads the public `catalog.json` by default; set `VITE_CATALOG_URL` to use another compatible catalog. Relative model and thumbnail paths resolve against that catalog's URL. No API token or back end is needed, and the build can be hosted from any static subdirectory over HTTPS. Previews lazy-load; full GLBs load only when opened.

Pushing to `main` redeploys GitHub Pages. The workflow checks out only the app and `catalog.json`; models and thumbnails load from `raw.githubusercontent.com` at runtime.

## Add or update a collection

1. Publish the collection folder as described in [Publishing model sets](docs/publishing-model-sets.md).
2. Append its folder name to [`collections.json`](collections.json).
3. Run `node scripts/build-catalog.mjs` to rebuild the root `catalog.json` (this also refreshes each model's `searchText` from its sidecar), then commit it.

## Asset production references

- [Complete Asset Agent Kit](docs/complete-asset-agent-kit.md): standards, schema, taxonomy, examples and validation scripts.
- [Mid-poly art reference gallery](docs/art-references/README.md): indoor and outdoor style studies and the original art-direction board.
- [Asset customization](docs/asset-customization.md): finish and color options without duplicate geometry.
- [Greenery Library checklist](docs/greenery-library.md): planned plant collections and variants, with finished work checked off.
- [`assets/`](assets/README.md): older per-model package copies, kept for reference and not needed for new sets.
