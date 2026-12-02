'use strict';
const {readFileSync} = require('node:fs');
const {join} = require('node:path');
const {runInNewContext} = require('node:vm');
const {test} = require('node:test');
const assert = require('node:assert/strict');
const source = readFileSync(join(__dirname, '../site/assets/search.js'), 'utf8');
function fixture(labels) {
  const items = labels.map(textContent => ({textContent, hidden: false}));
  const status = {textContent: '', dataset: {empty: 'No results', result: 'Matches'}};
  let handle;
  const input = {value: '', addEventListener(event, fn) {assert.equal(event, 'input'); handle = fn;}};
  const results = {hidden: true, querySelectorAll() {return items;}};
  const section = {hidden: true, querySelector(s) {return ({input, ul: results, '[role="status"]': status})[s];}};
  runInNewContext(source, {document: {querySelector() {return section;}}});
  return {items, status, results, section, query(value) {input.value = value; handle();}};
}
test('search is progressively enabled and matches multiple case-insensitive terms', () => {
  const f = fixture(['Backups and recovery', 'Installation', 'Recovery notes']);
  assert.equal(f.section.hidden, false);
  f.query('BACKUP recovery');
  assert.deepEqual(f.items.map(x => x.hidden), [false,true,true]);
  assert.equal(f.status.textContent, 'Matches: 1');
  assert.equal(f.results.hidden, false);
});
test('Arabic diacritics and tatweel do not prevent matching', () => {
  const f = fixture(['النَّسخ الاحتياطي', 'التثبيت']);
  f.query('النـسخ');
  assert.deepEqual(f.items.map(x => x.hidden), [false,true]);
});
test('empty, unmatched and literal HTML queries are handled as text', () => {
  const f = fixture(['Install', '<script>']);
  f.query('missing'); assert.equal(f.results.hidden,true); assert.equal(f.status.textContent,'No results');
  f.query('<script>'); assert.deepEqual(f.items.map(x=>x.hidden), [true,false]);
  f.query('   '); assert.equal(f.results.hidden,true); assert.equal(f.status.textContent,'');
});
test('script is safe on pages without search markup', () => {
  assert.doesNotThrow(()=>runInNewContext(source,{document:{querySelector(){return null;}}}));
});
