// Date added is the catalog's first-publication timestamp, not a local edit date.
const utcTimestamp = /^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})(?:\.\d+)?(?:Z|\+00:00)$/;
const names = new Intl.Collator(undefined, { numeric: true });
const dates = new Intl.DateTimeFormat(undefined, { dateStyle: 'medium', timeZone: 'UTC' });

export function parseDateAdded(value) {
  const match = typeof value === 'string' ? utcTimestamp.exec(value) : null;
  if (!match) return null;
  const time = Date.parse(value);
  // Date.parse sometimes rolls an invalid calendar date into the next month.
  return Number.isFinite(time) && new Date(time).toISOString().slice(0, 19) === match[1] ? time : null;
}

export function readDateAdded(record) {
  return parseDateAdded(record?.dateAdded) ?? parseDateAdded(record?.date_added);
}

const compareIds = (a, b) => a === b ? 0 : a < b ? -1 : 1;

export function sortByDateAdded(rows, order = -1) {
  return rows.map(row => ({ row, time: readDateAdded(row) })).sort((a, b) => {
    // Missing values belong last in both directions; keep ties stable when flipped.
    if (a.time === null && b.time !== null) return 1;
    if (a.time !== null && b.time === null) return -1;
    if (a.time !== null && a.time !== b.time) return order * (a.time - b.time);
    return names.compare(a.row.name, b.row.name) || compareIds(a.row.id, b.row.id);
  }).map(({ row }) => row);
}

export function dateAddedDetails(record) {
  const time = readDateAdded(record);
  return time === null ? null : { iso: new Date(time).toISOString(), label: dates.format(time) };
}
