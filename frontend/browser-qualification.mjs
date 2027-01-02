import { spawn } from 'node:child_process'
import { setTimeout as delay } from 'node:timers/promises'
import { chromium } from 'playwright'

const port = 4173
const server = spawn('npm', ['run', 'preview', '--', '--host', '127.0.0.1', '--port', String(port)], {
  stdio: ['ignore', 'pipe', 'pipe'],
  detached: true,
})

try {
  const browserTimeout = 15000
  let ready = false
  for (let attempt = 0; attempt < 30; attempt += 1) {
    try {
      const response = await fetch(`http://127.0.0.1:${port}/`)
      if (response.ok) { ready = true; break }
    } catch { /* server is still starting */ }
    await delay(250)
  }
  if (!ready) throw new Error('Vite preview server did not start')

  const browser = await chromium.launch({
    headless: true,
    timeout: browserTimeout,
    args: ['--no-sandbox', '--disable-dev-shm-usage'],
    ...(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {}),
  })
  const context = await browser.newContext()
  const page = await context.newPage()
  await page.addInitScript(() => {
    class QualificationSpeechRecognition {
      start() {
        this.onstart?.()
        setTimeout(() => {
          this.onresult?.({ results: [{ 0: { transcript: 'search for water' }, isFinal: true }], length: 1 })
          this.onend?.()
        }, 20)
      }
    }
    window.SpeechRecognition = QualificationSpeechRecognition
  })
  await page.route('**/api/**', async route => {
    const url = new URL(route.request().url())
    let body = []
    if (url.pathname === '/api/workspaces') body = [{ id: 1, name: 'Qualification workspace', description: '', topics: [], created_at: '2027-01-02T00:00:00Z' }]
    else if (url.pathname.endsWith('/sources/health')) body = []
    else if (url.pathname === '/api/workspaces/1/sources') body = [{ id: 7, name: 'Qualification source', url: 'https://example.test/feed', kind: 'rss', modality: 'text', source_family: 'research', languages: ['en'], coverage_countries: [], primary_source: false, consecutive_failures: 0, refresh_interval_minutes: 60 }]
    else if (url.pathname.endsWith('/staleness')) body = { source_id: 7, stale: false, reason: 'fresh', age_seconds: 30, refresh_interval_seconds: 3600 }
    else if (url.pathname.endsWith('/history')) body = [{ id: 1, event_type: 'content_changed', occurred_at: '2027-01-02T00:00:00Z', content_hash: 'qualification-hash' }]
    else if (url.pathname.endsWith('/commands')) {
      const request = JSON.parse(route.request().postData() || '{}')
      body = request.action === 'preview'
        ? { status: 'preview_ready', command: 'search', text: request.text, explanation: 'Search indexed observations.', slots: { query: 'water' }, session_id: 'qualification-session', confirmation_token: 'qualification-token', expires_at: '2027-01-02T00:05:00Z' }
        : request.action === 'confirm'
          ? { status: 'executed', command: 'search', session_id: request.session_id, result: [] }
          : { status: 'cancelled', command: 'search', session_id: request.session_id }
    }
    else if (url.pathname.endsWith('/items')) body = []
    else if (url.pathname.endsWith('/clusters') || url.pathname.endsWith('/entities')) body = []
    else if (url.pathname.endsWith('/graph')) body = { relationships: [] }
    await route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(body) })
  })

  page.setDefaultTimeout(browserTimeout)
  await page.goto(`http://127.0.0.1:${port}/`, { waitUntil: 'domcontentloaded', timeout: browserTimeout })
  await page.waitForTimeout(1000)
  await page.getByText('Synoptic', { exact: true }).first().waitFor()
  const voiceButton = page.getByRole('button', { name: 'Speak a command' })
  await voiceButton.waitFor()
  await voiceButton.click()
  await page.getByRole('dialog', { name: 'Voice command preview' }).waitFor()
  await page.getByRole('button', { name: 'Confirm command' }).click()
  await page.getByText('Executed: search', { exact: true }).waitFor()
  await page.getByRole('button', { name: 'Routes' }).click()
  await page.getByText('LIVE SPATIAL PLANNING', { exact: true }).waitFor()
  await page.getByRole('button', { name: 'Sources', exact: true }).first().click()
  await page.getByText('Connected sources', { exact: true }).waitFor()
  await page.getByRole('button', { name: 'Inspect history' }).click()
  await page.getByText('content changed', { exact: true }).waitFor()

  const unlabeled = await page.locator('button').evaluateAll(buttons => buttons
    .filter(button => !(button.textContent || '').trim() && !button.getAttribute('aria-label') && !button.getAttribute('title'))
    .map(button => button.outerHTML))
  if (unlabeled.length) throw new Error(`Unlabelled buttons: ${unlabeled.join('\n')}`)
  const unlabeledFields = await page.locator('input, textarea, select').evaluateAll(fields => fields
    .filter(field => !field.getAttribute('aria-label') && !field.labels?.length)
    .map(field => field.outerHTML))
  if (unlabeledFields.length) throw new Error(`Unlabelled form fields: ${unlabeledFields.join('\n')}`)

  const manifest = await page.request.get(`http://127.0.0.1:${port}/manifest.webmanifest`)
  if (!manifest.ok()) throw new Error('PWA manifest is not reachable')
  const manifestBody = await manifest.json()
  if (manifestBody.name !== 'Synoptic' || manifestBody.display !== 'standalone') throw new Error('PWA manifest contract failed')
  const hasServiceWorker = await page.evaluate(() => 'serviceWorker' in navigator)
  if (!hasServiceWorker) throw new Error('Service worker API is unavailable')

  await context.setOffline(true)
  await page.reload({ waitUntil: 'domcontentloaded', timeout: browserTimeout })
  await page.getByText(/Offline mode:/).waitFor()
  await context.setOffline(false)

  await browser.close()
  console.log('Browser qualification passed')
} finally {
  try { process.kill(-server.pid, 'SIGTERM') } catch { server.kill('SIGTERM') }
}
