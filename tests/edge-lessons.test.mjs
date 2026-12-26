// The marking server asks for the same lesson questions as the page shows (PACK-LISTS-01). Red: a lesson got other questions, so run `npm run build:edge` (see the commit pin in tools/build-edge.mjs) and deploy `api`.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import LESSONS from '../supabase/functions/_shared/lessons.js';

const dir = new URL('../web/content/', import.meta.url), units = fs.readdirSync(dir).filter(f => /^stage\d+-unit\d\d\.json$/.test(f)).map(f => f.replace('.json', '')).sort();
const line = s => [s.id, s.stops.map(x => x.id), s.req.map(q => [q.id, q.obj]), s.prac.map(q => [q.id, q.obj])];
test('every unit of the site is known to the server, with the same questions in Core and Practice', () => {
  assert.deepEqual(Object.keys(LESSONS).sort(), units);
  const old = units.filter(u => JSON.stringify(LESSONS[u].map(line)) !== JSON.stringify(JSON.parse(fs.readFileSync(new URL(u + '.json', dir), 'utf8')).sections.map(line)));
  assert.deepEqual(old, [], 'lists of an older lesson');
});
