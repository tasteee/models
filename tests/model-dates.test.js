import { test } from 'node:test';
import assert from 'node:assert/strict';
import { dateAddedDetails, parseDateAdded, readDateAdded, sortByDateAdded } from '../src/model-dates.js';

test('valid UTC dates parse; invalid and missing values remain undated', () => {
  for (const value of [null, '', '2026-04-20', '2026-04-20T13:31:00', '2026-04-20T13:31:00-06:00', '2026-02-30T09:00:00Z', '2026-01-01T24:00:00Z']) {
    assert.equal(parseDateAdded(value), null);
  }
  assert.equal(parseDateAdded('2024-02-29T09:45:21.075Z'), Date.UTC(2024, 1, 29, 9, 45, 21, 75));
  assert.equal(parseDateAdded('2026-06-03T10:14:15+00:00'), Date.UTC(2026, 5, 3, 10, 14, 15));
  assert.equal(readDateAdded({ dateAdded: 'unknown', date_added: '1970-01-01T00:00:00Z' }), 0);
  assert.equal(dateAddedDetails({ date_added: '1970-01-01T00:00:00Z' }).iso, '1970-01-01T00:00:00.000Z');
  assert.equal(dateAddedDetails({}), null);
});

test('newest first is default, old-first reverses dates, ties are deterministic, undated last', () => {
  const rows = [
    { id: '1', name: 'Undated A' },
    { id: '4', name: 'Item 7', dateAdded: '2026-12-05T19:00:00Z' },
    { id: '2', name: 'New', dateAdded: '2026-12-06T00:00:00Z' },
    { id: '5', name: 'Item 7', date_added: '2026-12-05T19:00:00+00:00' },
    { id: '3', name: 'Old', dateAdded: '2024-12-02T00:00:00Z' },
    { id: '6', name: 'Undated B', dateAdded: 'not available' },
    { id: '7', name: 'Item 2', dateAdded: '2026-12-05T19:00:00Z' },
  ];
  const ids = models => models.map(model => model.id);
  assert.deepEqual(ids(sortByDateAdded(rows)), ['2', '7', '4', '5', '3', '1', '6']);
  assert.deepEqual(ids(sortByDateAdded(rows.toReversed(), 1)), ['3', '7', '4', '5', '2', '1', '6']);
  assert.deepEqual(ids(rows), ['1', '4', '2', '5', '3', '6', '7']);
});
