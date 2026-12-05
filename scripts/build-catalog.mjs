// Rebuild the viewer index from the public collection catalogs.
import { readFileSync, writeFileSync } from 'node:fs';
const root = new URL('../', import.meta.url);
const { collections: names } = JSON.parse(readFileSync(new URL('collections.json', root), 'utf8'));
const assets = names.flatMap((collection) => {
  const data = JSON.parse(readFileSync(new URL(collection + '/catalog.json', root), 'utf8'));
  const prefix = (path) => collection + '/' + path;
  return data.assets.map((asset) => ({
    ...asset, collection, model: prefix(asset.model), thumbnail: prefix(asset.thumbnail),
    ...(asset.metadata ? { metadata: prefix(asset.metadata) } : {}),
    lods: (asset.lods ?? []).map((lod) => ({ ...lod, model: prefix(lod.model) })),
  }));
});
for (const key of ['id','slug']) {
  if (new Set(assets.map((asset) => asset[key])).size !== assets.length) throw new Error('Duplicate ' + key);
}
writeFileSync(new URL('catalog.json', root), JSON.stringify({ version: 1, title: 'Tasteee Models', assets }, null, 2) + '\n');
