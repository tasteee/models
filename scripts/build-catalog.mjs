// Rebuild the viewer index from the public collection catalogs.
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { metadataSearchText } from '../src/model-search.js';
import { parseDateAdded } from '../src/model-dates.js';
const root = new URL('../', import.meta.url);
const { collections: names } = JSON.parse(readFileSync(new URL('collections.json', root), 'utf8'));
const assets = names.flatMap((collection) => {
  const data = JSON.parse(readFileSync(new URL(collection + '/catalog.json', root), 'utf8'));
  const prefix = (path) => collection + '/' + path;
  return data.assets.map((asset) => {
    const conventionalMetadata = prefix(asset.slug + '.metadata.json');
    const metadata = asset.metadata ? prefix(asset.metadata)
      : existsSync(new URL(conventionalMetadata, root)) ? conventionalMetadata : undefined;
    const sidecar = metadata && JSON.parse(readFileSync(new URL(metadata, root), 'utf8'));
    const dateAdded = [sidecar?.date_added, asset.dateAdded].find((candidate) => parseDateAdded(candidate) !== null);
    const { dateAdded: ignoredPreviousDate, ...base } = asset;
    return {
      ...base, ...(dateAdded ? { dateAdded } : {}), collection, model: prefix(asset.model), thumbnail: prefix(asset.thumbnail),
      ...(metadata ? { metadata } : {}),
      lods: (asset.lods ?? []).map((lod) => ({ ...lod, model: prefix(lod.model) })),
      category: sidecar?.category ?? asset.category,
      tags: sidecar?.tags ?? asset.tags,
      searchText: sidecar ? metadataSearchText(sidecar) : '',
    };
  });
});
for (const key of ['id','slug']) {
  if (new Set(assets.map((asset) => asset[key])).size !== assets.length) throw new Error('Duplicate ' + key);
}
writeFileSync(new URL('catalog.json', root), JSON.stringify({ version: 1, title: 'Tasteee Models', assets }, null, 2) + '\n');
