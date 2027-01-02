// A page test that prints FAIL and still leaves with 0 is counted as green: e2e_mobile hid 14 faults that way, and 19 others could have (TEST-RED-01). node tests/red.test.mjs
import fs from 'node:fs'; import assert from 'node:assert/strict';
const dir = new URL('./', import.meta.url), tests = fs.readdirSync(dir).filter(f => /^(e2e|test_)\w*\.py$/.test(f));
const mute = tests.filter(f => !/SystemExit|exit\(|assert /.test(fs.readFileSync(new URL(f, dir), 'utf8').trim().split('\n').slice(-8).join('\n')));
assert.deepEqual(mute, [], 'these tests end without an exit code for a failure');
console.log(`red.test: ${tests.length} page tests, each can turn red`);
