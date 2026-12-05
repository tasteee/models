export function normalizeSearch(value) {
  return value.normalize('NFKD').toLowerCase()
    .replace(/\p{M}/gu, '')
    .replace(/[^\p{L}\p{N}]+/gu, ' ')
    .trim();
}

function textValues(value) {
  if (typeof value === 'string') return [value];
  if (value && typeof value === 'object') return Object.values(value).flatMap(textValues);
  return [];
}

export function metadataSearchText(metadata) {
  const fields = [
    metadata.description,
    metadata.category, metadata.subcategories, metadata.tags, metadata.aliases,
    metadata.materials, metadata.colors, metadata.environment,
    metadata.placement?.surfaces, metadata.style?.id, metadata.context,
    metadata.variant_attributes, metadata.relationships?.collection_ids,
  ];
  return [...new Set(fields.flatMap(textValues).map(normalizeSearch).filter(Boolean))].join(' ');
}

export function modelSearchText(asset) {
  return [
    asset.name, asset.slug, asset.collection, asset.growthStage, asset.season, asset.shape,
    asset.searchText, metadataSearchText(asset),
  ].flatMap(textValues).map(normalizeSearch).filter(Boolean).join(' ');
}
