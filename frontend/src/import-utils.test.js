import test from 'node:test'
import assert from 'node:assert/strict'
import { parseCsv, recordsFromCsv } from './import-utils.js'

test('parses quoted commas, escaped quotes, and multiline CSV fields', () => {
  const rows = parseCsv('name,url,description\n"News, Daily",https://example.test,"A ""quoted"" note\nwith a second line"')
  assert.deepEqual(rows, [
    ['name', 'url', 'description'],
    ['News, Daily', 'https://example.test', 'A "quoted" note\nwith a second line'],
  ])
})

test('reports invalid rows while retaining valid source records', () => {
  const result = recordsFromCsv('name,url\nGood,https://good.test\nBroken,not-a-url\n"Quoted, Name",https://quoted.test')
  assert.equal(result.records.length, 2)
  assert.equal(result.records[1].name, 'Quoted, Name')
  assert.equal(result.errors.length, 1)
  assert.equal(result.errors[0].row, 3)
})

test('rejects manifests without a URL column', () => {
  const result = recordsFromCsv('name,kind\nExample,rss')
  assert.equal(result.records.length, 0)
  assert.match(result.errors[0].message, /url or link column/)
})
