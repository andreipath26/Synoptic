const REQUIRED_URL = /^https?:\/\//i

export function parseCsv(text) {
  const rows = []
  let row = []
  let field = ''
  let quoted = false
  let i = 0

  const pushField = () => { row.push(field); field = '' }
  const pushRow = () => {
    if (row.length || field.length) {
      pushField()
      if (row.some(value => value.trim() !== '')) rows.push(row)
      row = []
    }
  }

  while (i < text.length) {
    const char = text[i]
    if (quoted) {
      if (char === '"') {
        if (text[i + 1] === '"') { field += '"'; i += 2; continue }
        quoted = false
      } else {
        field += char
      }
      i += 1
      continue
    }
    if (char === '"' && field === '') { quoted = true; i += 1; continue }
    if (char === ',') { pushField(); i += 1; continue }
    if (char === '\n') { pushRow(); i += 1; continue }
    if (char === '\r') { if (text[i + 1] === '\n') i += 1; pushRow(); i += 1; continue }
    field += char
    i += 1
  }
  if (quoted) throw new Error('CSV contains an unterminated quoted field.')
  if (field.length || row.length) pushRow()
  return rows
}

export function recordsFromCsv(text) {
  const rows = parseCsv(text)
  if (rows.length < 2) return { records: [], errors: [{ row: 1, message: 'CSV must contain a header row and at least one source row.' }] }
  const headers = rows[0].map(value => value.trim().toLowerCase())
  const nameIndex = Math.max(headers.indexOf('name'), headers.indexOf('title'))
  const urlIndex = Math.max(headers.indexOf('url'), headers.indexOf('link'))
  if (urlIndex < 0) return { records: [], errors: [{ row: 1, message: 'CSV must contain a url or link column.' }] }
  const records = []
  const errors = []
  rows.slice(1).forEach((values, offset) => {
    const row = offset + 2
    const record = Object.fromEntries(headers.map((header, index) => [header, (values[index] || '').trim()]))
    const name = record.name || record.title || values[nameIndex] || record[urlIndex] || values[urlIndex]
    const url = record.url || record.link || values[urlIndex]
    if (!name || !REQUIRED_URL.test(url || '')) {
      errors.push({ row, message: 'Skipped: name/title and an HTTP(S) url are required.' })
      return
    }
    records.push({ ...record, name, url })
  })
  return { records, errors }
}

export function normalizeSourceRecord(record, row = null) {
  const name = String(record.name || record.title || record.url || record.link || '').trim()
  const url = String(record.url || record.link || '').trim()
  if (!name || !REQUIRED_URL.test(url)) return { record: null, error: { row, message: 'Name/title and an HTTP(S) url are required.' } }
  return { record: { ...record, name, url }, error: null }
}
