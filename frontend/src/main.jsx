import { useEffect, useRef, useState } from 'preact/hooks'
import { recordsFromCsv, normalizeSourceRecord } from './import-utils.js'
import { render } from 'preact'
import './styles.css'

function Icon({ children }) { return <span className="icon" aria-hidden="true">{children}</span> }

function Metric({ value, label, tone, delta }) {
  return <div className="metric">
    <div className={`metric-icon ${tone}`}><Icon>{tone === 'cyan' ? '▤' : tone === 'amber' ? '△' : tone === 'green' ? '✓' : '↻'}</Icon></div>
    <div><strong>{value}</strong><span>{label}</span></div>
    <em>{delta}</em>
  </div>
}

function Priority({ value }) { return <span className={`priority ${value.toLowerCase()}`}>{value}</span> }

function ActivityCard({ item }) {
  return <article className="activity-card">
    <div className="thumb"><span>{item.icon}</span></div>
    <div className="activity-body">
      <div className="source-line"><b>{item.source}</b><span>•</span><span>{item.time}</span></div>
      <div className="activity-title-row"><h3><a href={item.url} target="_blank" rel="noreferrer">{item.title}</a></h3><Priority value={item.priority} /></div>
      <p>{item.text}</p>
      <div className="tag-row">{item.tags.map(tag => <span className="tag" key={tag}>{tag}</span>)}</div>
      <div className="item-actions"><button onClick={() => window.open(item.url, '_blank', 'noopener,noreferrer')}>↗ Open original</button><button onClick={() => navigator.clipboard?.writeText(item.url)}>Copy link</button></div>
    </div>
  </article>
}

function SourceHealth({ health = [], apiConnected = false, onViewSources }) {
  const rows = health.map(source => [source.name, source.kind, source.consecutive_failures ? 'Degraded' : 'Healthy'])
  const healthy = rows.filter(row => row[2] === 'Healthy').length
  return <section className="panel source-health">
    <header><h2>Source health</h2><button className="text-button" onClick={onViewSources}>View sources →</button></header>
    <div className="health-summary"><span className="health-ring">{rows.length ? Math.round((healthy / rows.length) * 100) : 0}%</span><div><b>{healthy} of {rows.length} sources healthy</b><small>{rows.length ? 'Based on the latest collection run' : apiConnected ? 'No sources configured yet' : 'API unavailable'}</small></div></div>
    <div className="health-list">{rows.map(([name, type, status]) => <div className="health-row" key={name}><span className={`status-dot ${status.toLowerCase()}`} /><div><b>{name}</b><small>{type}</small></div><span className="health-state">{status}</span></div>)}</div>
  </section>
}

function ChangedPanel({ items, onViewAll }) {
  const recent = [...items].sort((a, b) => String(b.collected_at || '').localeCompare(String(a.collected_at || ''))).slice(0, 4)
  return <section className="panel changed-panel">
    <header><h2>What changed</h2><button className="text-button" onClick={onViewAll}>View all →</button></header>
    {recent.length ? recent.map(item => <button className="changed-row" key={item.id} onClick={() => window.open(item.url, '_blank', 'noopener,noreferrer')}><span>+</span><p><b>{item.source}</b> · {item.title}</p></button>) : <div className="empty-state"><span>No collected changes yet.</span></div>}
  </section>
}

function TopicActivity({ items }) {
  const counts = items.flatMap(item => item.matched_topics || []).reduce((map, topic) => ({ ...map, [topic]: (map[topic] || 0) + 1 }), {})
  const entries = Object.entries(counts).sort((a, b) => b[1] - a[1]).slice(0, 5)
  const max = entries[0]?.[1] || 1
  return <section className="panel topic-panel">
    <header><h2>Topic activity</h2><span className="panel-subtitle">Collected observations</span></header>
    {entries.length ? <div className="bars">{entries.map(([name, count]) => <div className="bar-row" key={name}><span>{name}</span><div><i style={{ width: `${Math.round((count / max) * 100)}%` }} /></div><b>{count}</b></div>)}</div> : <div className="empty-state"><span>No topics matched yet. Add topics to this workspace.</span></div>}
  </section>
}

function LivePanel({ items, sources }) {
  const latest = items[0]
  const source = latest ? sources.find(item => item.id === latest.source_id) : null
  return <section className="panel live-panel">
    <header><h2>Latest collected observation</h2><span className="live-dot"><i /> Collection status</span></header>
    {latest ? <button className="live-preview" onClick={() => window.open(latest.url, '_blank', 'noopener,noreferrer')}><span className="live-badge">NEW</span><div className="play">↗</div><div className="live-caption"><b>{latest.title}</b><small>{source?.name || 'Unknown source'} · Open original</small></div></button> : <div className="live-preview empty-state"><span>No collected observations yet.</span></div>}
    <div className="live-footer"><span>{sources.length} configured source{sources.length === 1 ? '' : 's'}</span><span>{items.length} collected item{items.length === 1 ? '' : 's'}</span></div>
  </section>
}

function Timeline({ items }) {
  const events = [...items].sort((a, b) => String(a.published_at || a.collected_at || '').localeCompare(String(b.published_at || b.collected_at || ''))).slice(-5).reverse()
  return <section className="panel timeline-panel">
    <header><h2>Timeline — collected developments</h2><span className="panel-subtitle">Latest five collected records</span></header>
    {events.length ? <div className="timeline"><div className="timeline-line" />{events.map((item, i) => <button className={`timeline-event e${i}`} key={item.id} onClick={() => window.open(item.url, '_blank', 'noopener,noreferrer')}><span className="timeline-dot" /><small>{item.published_at || item.collected_at}</small><b>{item.title}</b></button>)}</div> : <div className="empty-state"><span>No timeline events yet.</span></div>}
  </section>
}

function Sidebar({ mode, setMode, onAddSource, workspaces, workspaceId, onSelectWorkspace, onCreateWorkspace }) {
  const items = [['⌂', 'Workspace', 'world'], ['⌁', 'Monitor', 'command'], ['⌕', 'Research', 'research'], ['▤', 'Sources', 'sources']]
  const activeWorkspace = workspaces.find(workspace => workspace.id === workspaceId)
  return <aside className="sidebar">
    <div className="brand"><span className="brand-mark">◇</span><div><b>Synoptic</b><small>See what matters.</small></div></div>
    <label className="workspace-select"><span className="workspace-mark">◇</span><div><b>{activeWorkspace?.name || 'Select workspace'}</b><small>Workspace</small></div><select aria-label="Select workspace" value={workspaceId || ''} onChange={event => onSelectWorkspace(Number(event.currentTarget.value))}>{workspaces.map(workspace => <option value={workspace.id} key={workspace.id}>{workspace.name}</option>)}</select></label>
    <nav>{items.map(([icon, label, destination]) => <button className={destination === mode ? 'active' : ''} key={label} onClick={() => destination && setMode(destination)}><Icon>{icon}</Icon>{label}{label === 'Alerts' && <span className="nav-count">12</span>}</button>)}</nav>
    <div className="sidebar-section"><small>WORKSPACES</small>{workspaces.slice(0, 5).map((workspace, index) => <button key={workspace.id} onClick={() => onSelectWorkspace(workspace.id)}><span className={`workspace-bullet ${['cyan', 'purple', 'amber', 'green', 'cyan'][index]}`} />{workspace.name}</button>)}<button className="new-workspace-link" onClick={onCreateWorkspace}>＋ New workspace</button></div>
    <button className="add-source" onClick={onAddSource}><span>＋</span> Add source</button>
    <div className="sidebar-bottom"><span className="status-dot healthy" /><span>Local interface</span><small>v0.1.0</small></div>
  </aside>
}

function WorkspaceDialog({ onClose, onSaved }) {
  const [name, setName] = useState('')
  const [description, setDescription] = useState('')
  const [topics, setTopics] = useState('')
  const [error, setError] = useState('')
  const save = async event => { event.preventDefault(); setError(''); try { const response = await fetch('/api/workspaces', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ name, description, topics: topics.split(',').map(value => value.trim()).filter(Boolean) }) }); const body = await response.json(); if (!response.ok) throw new Error(body.detail || 'Could not create workspace'); onSaved(body) } catch (saveError) { setError(saveError.message) } }
  return <div className="dialog-backdrop" role="presentation"><form className="source-dialog panel" onSubmit={save}><header><h2>New workspace</h2><button type="button" className="text-button" onClick={onClose}>Close</button></header><label>Name<input value={name} onInput={event => setName(event.currentTarget.value)} placeholder="Example: Battery technology" required /></label><label>Description<textarea value={description} onInput={event => setDescription(event.currentTarget.value)} placeholder="What do you want to understand or keep up with?" /></label><label>Topics, phrases, or entities<input value={topics} onInput={event => setTopics(event.currentTarget.value)} placeholder="e.g. solid-state batteries, CATL, grid storage" /></label>{error && <div className="form-error">{error}</div>}<footer><button type="button" className="secondary" onClick={onClose}>Cancel</button><button className="primary">Create workspace</button></footer></form></div>
}

function VoiceCommand({ workspaceId }) {
  const [listening, setListening] = useState(false)
  const [transcript, setTranscript] = useState('')
  const [pendingCommand, setPendingCommand] = useState('')
  const [result, setResult] = useState('')
  const recognitionRef = useRef(null)
  const sessionRef = useRef(0)

  const cancel = () => {
    sessionRef.current += 1
    recognitionRef.current?.abort?.()
    recognitionRef.current = null
    setListening(false)
    setPendingCommand('')
    setResult('Voice command cancelled. Nothing was executed.')
  }

  const run = async () => {
    const command = pendingCommand.trim()
    if (!workspaceId || !command) return
    const session = sessionRef.current
    setPendingCommand('')
    setResult('Executing the confirmed command…')
    try {
      const response = await fetch(`/api/workspaces/${workspaceId}/commands`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text: command }),
      })
      const body = await response.json().catch(() => ({}))
      if (session !== sessionRef.current) return
      if (!response.ok) throw new Error(body.detail || 'Command failed')
      setResult(body.status === 'ok' ? `Executed: ${body.command}` : body.explanation || body.status)
    } catch (error) {
      if (session === sessionRef.current) setResult(error.message)
    }
  }

  const listen = () => {
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition
    if (!SpeechRecognition) {
      setResult('Browser speech recognition is unavailable. Type the command in the search box.')
      return
    }
    cancel()
    const session = sessionRef.current
    const recognition = new SpeechRecognition()
    recognitionRef.current = recognition
    recognition.lang = navigator.language || 'en-US'
    recognition.interimResults = true
    recognition.onstart = () => { if (session === sessionRef.current) { setListening(true); setResult('') } }
    recognition.onresult = event => {
      if (session !== sessionRef.current) return
      const text = Array.from(event.results).map(item => item[0].transcript).join('')
      setTranscript(text)
      if (event.results[event.results.length - 1].isFinal) {
        setListening(false)
        recognitionRef.current = null
        setPendingCommand(text.trim())
        setResult('Preview only. Confirm this exact command before it is sent to Synoptic.')
      }
    }
    recognition.onerror = () => {
      if (session === sessionRef.current) {
        setListening(false)
        recognitionRef.current = null
        setResult('Speech recognition failed; no audio was stored and no command was executed.')
      }
    }
    recognition.onend = () => { if (session === sessionRef.current) setListening(false) }
    recognition.start()
  }

  return <div className="voice-command" aria-live="polite">
    <button className={`voice-button ${listening ? 'listening' : ''}`} onClick={listen} aria-label={listening ? 'Listening for a command' : 'Speak a command'} disabled={listening}>{listening ? '●' : '🎙'}</button>
    {transcript && <span className="voice-transcript" title={result}>{transcript}</span>}
    {pendingCommand && <div className="voice-confirmation" role="dialog" aria-label="Confirm voice command">
      <strong>Command preview</strong>
      <code>{pendingCommand}</code>
      <span>No action has run yet. The confirmed text will use Synoptic’s deterministic command endpoint.</span>
      <div><button className="primary" onClick={run}>Confirm and execute</button><button className="secondary" onClick={cancel}>Cancel</button></div>
    </div>}
    {result && <span className="voice-result">{result}</span>}
  </div>
}
function SubsystemStatus({ errors }) {
  const entries = Object.entries(errors || {})
  if (!entries.length) return null
  return <section className="runtime-banner runtime-warning" role="status">
    <strong>Some workspace data is unavailable.</strong>
    <ul>{entries.map(([name, message]) => <li key={name}><b>{name}:</b> {message}</li>)}</ul>
    <span>Other loaded data remains visible; retry the workspace or inspect the affected subsystem.</span>
  </section>
}

function ManifestReport({ report }) {
  if (!report) return null
  return <section className="runtime-banner runtime-warning manifest-report" role="status">
    <strong>Source manifest import report</strong>
    <span>{report.imported} imported, {report.failed} failed, {report.total} valid source record{report.total === 1 ? '' : 's'} processed.</span>
    {report.errors?.length > 0 && <ul>{report.errors.slice(0, 8).map((error, index) => <li key={index}>{error.row ? `Row ${error.row}: ` : ''}{error.message}</li>)}</ul>}
    {report.errors?.length > 8 && <span>…and {report.errors.length - 8} more reported errors.</span>}
  </section>
}


function SearchResults({ results, query, onClose }) {
  if (!query) return null
  return <section className="search-results panel"><header><h2>Search results</h2><button className="text-button" onClick={onClose}>Close</button></header>{results.length ? results.map(item => <button className="search-result" key={item.id} onClick={() => window.open(item.url, '_blank', 'noopener,noreferrer')}><b>{item.title}</b><small>{item.country || 'Unknown location'} · {item.language || 'Unknown language'} · {item.observation_type}</small><p>{item.summary}</p><span className="result-link">Open original ↗</span></button>) : <div className="empty-state"><span>No indexed observations matched “{query}”.</span></div>}</section>
}

function Header({ mode, setMode, onUpdate, syncing, runtime, apiConnected, onAddSource, workspaceId, workspaceName, search, setSearch, onSearch, searchBusy }) {
  return <>
    <header className="topbar"><div className="search"><Icon>⌕</Icon><input value={search} onInput={event => setSearch(event.currentTarget.value)} onKeyDown={event => { if (event.key === 'Enter') onSearch() }} placeholder="Search collected observations…" aria-label="Search collected observations" /><kbd>↵</kbd>{searchBusy && <span className="search-status">Searching…</span>}<VoiceCommand workspaceId={workspaceId} /></div><div className="top-actions"><span className={`runtime-badge ${runtime.mode}`} title={runtime.reason}>{runtime.label}</span><span className="synced"><i /> {runtime.mode === 'offline' ? 'Offline' : apiConnected ? 'API connected' : 'API unavailable'}</span><span className="user-label">Synoptic user</span></div></header>
    <div className="workspace-head"><div><div className="eyebrow">USER-DEFINED MONITORING WORKSPACE</div><h1>{mode === 'sources' ? 'Sources' : workspaceName || 'Workspace'}</h1><p>{mode === 'sources' ? 'Manage, test, and export the sources feeding this workspace.' : 'See what matters across your selected sources.'}</p></div><div className="workspace-actions">{mode === 'sources' && <button className="secondary" onClick={onAddSource}>＋ Add source</button>}<button className="primary" onClick={onUpdate}>{syncing ? '↻ Updating…' : '↻ Run update'}</button></div></div>
    <div className="mode-tabs" role="tablist">{[['command','Command Center','Maximum situational awareness and information density'],['research','Research Desk','Deep investigation, analysis, and writing'],['world','Modular World View','A flexible, configurable overview that becomes your workspace'],['sources','Sources','Ingestion, provenance, and source health']].map(([key, label, hint], index) => <button key={key} className={mode === key ? 'active' : ''} onClick={() => setMode(key)} role="tab" aria-selected={mode === key}><span className="mode-letter">{String.fromCharCode(65 + index)}</span><b>{label}</b><small>{hint}</small></button>)}</div>
  </>
}

function SourcesView({ sources, workspaceId, onAddSource, onEdit, onDelete, onImport, onImportManifest, onImportFile, onCatalogAdd }) {
  const [catalog, setCatalog] = useState([])
  const [catalogQuery, setCatalogQuery] = useState('')
  const [catalogFamily, setCatalogFamily] = useState('')
  const [catalogBusy, setCatalogBusy] = useState(false)
  const [catalogError, setCatalogError] = useState('')
  const [directoryMode, setDirectoryMode] = useState(false)
  const loadCatalog = async () => { setCatalogBusy(true); setCatalogError(''); try { const params = new URLSearchParams({ q: catalogQuery, limit: '100' }); if (catalogFamily) params.set('family', catalogFamily); const endpoint = directoryMode ? '/api/source-directory' : '/api/discover/sources'; const response = await fetch(`${endpoint}?${params}`); const body = await response.json(); if (!response.ok) throw new Error(body.detail || 'Could not load source catalog'); setCatalog(directoryMode ? (body.candidates || []).map(source => ({ source, score: 0, reasons: ['Live public registry record'] })) : (body.candidates || [])) } catch (error) { setCatalogError(error.message) } finally { setCatalogBusy(false) } }
  useEffect(() => { loadCatalog() }, [directoryMode])
  const configuredUrls = new Set(sources.map(source => source.url))
  const families = [...new Set(catalog.map(candidate => candidate.source.source_family))].sort()
  return <main className="sources-layout"><section className="panel source-manager"><header><div><h2>Connected sources</h2><small>{sources.length} configured · documents, media, files, feeds, APIs, and datasets</small></div><div className="source-manager-actions"><label className="secondary import-button">Import file<input type="file" accept=".txt,.md,.markdown,.html,.htm,.csv,.json,.geojson,.xml,.cap,.pdf,.docx,.odt,.mp4,.m4v,.webm,.mov,.mkv,.avi,.mp3,.m4a,.aac,.wav,.flac,.ogg,.oga,.opus" onChange={onImportFile} /></label><label className="secondary import-button">Import OPML<input type="file" accept=".opml,.xml,text/xml,application/xml" onChange={onImport} /></label><label className="secondary import-button">Import source manifest<input type="file" accept=".opml,.xml,.json,.csv,application/json,text/csv,text/xml" onChange={onImportManifest} /></label><button className="secondary" onClick={() => window.open(`/api/workspaces/${workspaceId}/sources.opml`, '_blank')}>Export OPML</button><button className="primary" onClick={onAddSource}>＋ Add source</button></div></header>{sources.length === 0 && <div className="empty-state"><b>No sources yet</b><span>Add a public URL, document, media endpoint, or import a local source manifest.</span><button className="primary" onClick={onAddSource}>Add your first source</button></div>}{sources.map(source => <div className="managed-source" key={source.id}><span className={`status-dot ${source.consecutive_failures ? 'degraded' : 'healthy'}`} /><div className="managed-source-main"><b>{source.name}</b><small>{source.kind.toUpperCase()} · {source.url}</small><div className="source-tags">{source.modality && <span className="tag">{source.modality}</span>}{source.source_family && <span className="tag">{source.source_family}</span>}{source.publisher_country && <span className="tag">Publisher: {source.publisher_country}</span>}{(source.languages || []).slice(0, 3).map(language => <span className="tag" key={language}>{language}</span>)}{source.primary_source && <span className="tag primary-tag">Primary</span>}</div></div><div className="managed-source-meta"><span>{source.last_success_at ? 'Healthy' : source.last_error ? 'Needs attention' : 'Not checked'}</span><small>{source.consecutive_failures ? `${source.consecutive_failures} failures` : source.coverage_countries?.length ? `Covers ${source.coverage_countries.length} countries` : `Every ${source.refresh_interval_minutes || 60} min`}</small>{source.next_attempt_at && <small>Next: {source.next_attempt_at}</small>}</div><div className="managed-source-actions"><button className="text-button" onClick={() => onEdit(source)}>Edit</button><button className="text-button danger" onClick={() => onDelete(source)}>Delete</button></div></div>)}<section className="catalog-browser"><header><div><h3>{directoryMode ? 'Global source directories' : 'Curated public source catalog'}</h3><small>{directoryMode ? 'Search live registries containing thousands of public portals and datasets.' : 'Browse by information family; add any public source to this workspace.'}</small></div><div className="catalog-header-actions"><button className="secondary" onClick={() => setDirectoryMode(value => !value)}>{directoryMode ? 'Use curated catalog' : 'Search thousands of directory records'}</button><span className="pill">Free/public first</span></div></header><form className="catalog-filters" onSubmit={event => { event.preventDefault(); loadCatalog() }}><input value={catalogQuery} onInput={event => setCatalogQuery(event.currentTarget.value)} placeholder="Search datasets, research, alerts, maps, software…" /><select value={catalogFamily} onChange={event => { setCatalogFamily(event.currentTarget.value); setTimeout(loadCatalog, 0) }}><option value="">All families</option>{families.map(family => <option key={family} value={family}>{family}</option>)}</select><button className="secondary" disabled={catalogBusy}>{catalogBusy ? 'Loading…' : 'Search'}</button></form>{catalogError && <div className="form-error">{catalogError}</div>}<div className="catalog-results">{catalog.map(candidate => { const source = candidate.source; const configured = configuredUrls.has(source.url); return <article className="catalog-result" key={source.id}><div><b>{source.name}</b><small>{source.source_family} · {source.data_role} · {source.access_mode}</small><p>{source.description}</p></div><button className="secondary" disabled={configured} onClick={() => onCatalogAdd(source)}>{configured ? 'Connected' : 'Add source'}</button></article>})}</div></section></section></main>
}

function AddSourceDialog({ workspaceId, existing, onClose, onSaved }) {
  const [name, setName] = useState(existing?.name || '')
  const [url, setUrl] = useState(existing?.url || '')
  const [kind, setKind] = useState(existing?.kind || 'rss')
  const [modality, setModality] = useState(existing?.modality || 'text')
  const [sourceFamily, setSourceFamily] = useState(existing?.source_family || 'other')
  const [dataRole, setDataRole] = useState(existing?.data_role || 'observation')
  const [accessMode, setAccessMode] = useState(existing?.access_mode || 'public')
  const [publisherCountry, setPublisherCountry] = useState(existing?.publisher_country || '')
  const [languages, setLanguages] = useState((existing?.languages || []).join(', '))
  const [coverageCountries, setCoverageCountries] = useState((existing?.coverage_countries || []).join(', '))
  const [sourceCategory, setSourceCategory] = useState(existing?.source_category || 'unknown')
  const [primarySource, setPrimarySource] = useState(Boolean(existing?.primary_source))
  const [refreshInterval, setRefreshInterval] = useState(existing?.refresh_interval_minutes || 60)
  const [googleQuery, setGoogleQuery] = useState('')
  const [googleLanguage, setGoogleLanguage] = useState('en')
  const [googleCountry, setGoogleCountry] = useState('US')
  const [error, setError] = useState('')
  const [discovering, setDiscovering] = useState(false)
  const [suggestions, setSuggestions] = useState([])
  const save = async (event) => { event.preventDefault(); setError(''); try { const google = kind === 'google_news' && !existing; const path = google ? `/api/workspaces/${workspaceId}/sources/google-news` : existing ? `/api/workspaces/${workspaceId}/sources/${existing.id}` : `/api/workspaces/${workspaceId}/sources`; const payload = google ? { query: googleQuery, language: googleLanguage, country: googleCountry, refresh_interval_minutes: Number(refreshInterval) } : { name, url, kind, publisher_country: publisherCountry || null, languages: languages.split(',').map(value => value.trim()).filter(Boolean), coverage_countries: coverageCountries.split(',').map(value => value.trim()).filter(Boolean), source_category: sourceCategory, source_family: sourceFamily, data_role: dataRole, modality, access_mode: accessMode, primary_source: primarySource, refresh_interval_minutes: Number(refreshInterval) }; const response = await fetch(path, { method: existing ? 'PATCH' : 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) }); if (!response.ok) { const body = await response.json().catch(() => ({})); throw new Error(body.detail || 'Could not save source') } onSaved() } catch (err) { setError(err.message) } }
  const discover = async () => { setError(''); setDiscovering(true); try { const response = await fetch(`/api/discover?url=${encodeURIComponent(url)}`); const body = await response.json(); if (!response.ok) throw new Error(body.detail || 'Discovery failed'); setSuggestions(body.feeds || []) } catch (err) { setError(err.message) } finally { setDiscovering(false) } }
  return <div className="dialog-backdrop" role="presentation"><form className="source-dialog panel" onSubmit={save}><header><h2>{existing ? 'Edit source' : 'Add source'}</h2><button type="button" className="text-button" onClick={onClose}>Close</button></header>{kind !== 'google_news' && <><label>Name<input value={name} onInput={e => setName(e.currentTarget.value)} placeholder="Example: WHO alerts or field video feed" required /></label><label>Public or server-reachable URL<div className="discover-row"><input type="url" value={url} onInput={e => setUrl(e.currentTarget.value)} placeholder="https://example.org/document.pdf" required /><button type="button" className="secondary" onClick={discover} disabled={discovering}>{discovering ? '…' : 'Discover'}</button></div></label>{suggestions.length > 0 && <div className="suggestions"><small>Discovered feeds</small>{suggestions.map(feed => <button type="button" key={feed.url} onClick={() => { setUrl(feed.url); setKind('rss'); setModality('text') }}>{feed.url}</button>)}</div>}</>}<label>Ingestion format<select value={kind} onChange={e => setKind(e.currentTarget.value)}><option value="rss">RSS / Atom feed</option><option value="webpage">Webpage or document landing page</option><option value="auto">Auto-detect public source</option><option value="json_api">JSON API</option><option value="csv">CSV dataset</option><option value="xml">XML source</option><option value="cap">Common Alerting Protocol</option><option value="sitemap">Sitemap</option><option value="text">Plain text / Markdown</option><option value="gdelt">GDELT event export</option><option value="google_news">Google News search feed</option></select></label><label>Information modality<select value={modality} onChange={e => setModality(e.currentTarget.value)}><option value="text">Text / webpage</option><option value="document">Document / PDF / report</option><option value="image">Image / map</option><option value="audio">Audio / podcast</option><option value="video">Video / live stream</option><option value="structured">Structured data</option></select></label><label>Source family<select value={sourceFamily} onChange={e => setSourceFamily(e.currentTarget.value)}><option value="other">Other</option><option value="disaster">Disaster</option><option value="environment">Environment</option><option value="public-health">Public health</option><option value="humanitarian">Humanitarian</option><option value="government">Government</option><option value="economic">Economic</option><option value="science">Science</option><option value="research">Research</option><option value="cybersecurity">Cybersecurity</option><option value="software">Software</option><option value="geospatial">Geospatial</option><option value="knowledge">Knowledge</option><option value="events">Events</option></select></label><label>Data role<select value={dataRole} onChange={e => setDataRole(e.currentTarget.value)}><option value="observation">Observation</option><option value="alert">Alert</option><option value="dataset">Dataset</option><option value="research">Research record</option><option value="reference">Reference</option><option value="event">Event</option><option value="media">Media</option></select></label>{kind === 'google_news' && !existing && <><label>Search query<input value={googleQuery} onInput={e => setGoogleQuery(e.currentTarget.value)} placeholder="e.g. flood response" required /></label><label>Language code<input value={googleLanguage} onInput={e => setGoogleLanguage(e.currentTarget.value.toLowerCase())} placeholder="en" maxLength="10" required /></label><label>Country code<input value={googleCountry} onInput={e => setGoogleCountry(e.currentTarget.value.toUpperCase())} placeholder="US" maxLength="3" required /></label></>}<label>Refresh interval (minutes)<input type="number" min="1" max="10080" value={refreshInterval} onInput={e => setRefreshInterval(e.currentTarget.value)} required /></label><div className="source-metadata-heading">Global coverage metadata</div><label>Publisher country (ISO code)<input value={publisherCountry} onInput={e => setPublisherCountry(e.currentTarget.value.toUpperCase())} placeholder="e.g. KE, BR, JP" maxLength="3" /></label><label>Languages (comma-separated)<input value={languages} onInput={e => setLanguages(e.currentTarget.value)} placeholder="e.g. sw, en" /></label><label>Covered countries (comma-separated)<input value={coverageCountries} onInput={e => setCoverageCountries(e.currentTarget.value)} placeholder="e.g. KE, UG, TZ" /></label><label>Source category<select value={sourceCategory} onChange={e => setSourceCategory(e.currentTarget.value)}><option value="unknown">Unknown</option><option value="local_media">Local media</option><option value="official">Official / government</option><option value="ngo">NGO / humanitarian</option><option value="research">Research / academic</option><option value="community">Community / independent</option><option value="repository">Repository / technical</option></select></label><label className="checkbox-row"><input type="checkbox" checked={primarySource} onChange={e => setPrimarySource(e.currentTarget.checked)} /> Treat as a primary source where applicable</label>{error && <div className="form-error">{error}</div>}<footer><button type="button" className="secondary" onClick={onClose}>Cancel</button><button className="primary">{existing ? 'Save changes' : 'Add source'}</button></footer></form></div>
}

function WorldView({ items, health, sources, apiConnected, onViewSources }) {
  const [filter, setFilter] = useState('All')
  const visible = filter === 'All' ? items : items.filter(item => (item.observation_type || '').toLowerCase() === filter.toLowerCase())
  const viewAll = () => { setFilter('All'); document.getElementById('activity-stream')?.scrollIntoView({ behavior: 'smooth', block: 'start' }) }
  return <main className="dashboard-grid world-grid">
    <div className="metrics"><Metric value={visible.length} label="Visible observations" tone="cyan" delta="collected" /><Metric value={visible.filter(item => item.observation_type === 'event').length} label="Events" tone="amber" delta="collected" /><Metric value={items.length} label="Collected" tone="cyan" delta="total" /><Metric value={health.filter(source => !source.consecutive_failures).length} label="Sources healthy" tone="green" delta={health.length ? `${Math.round((health.filter(source => !source.consecutive_failures).length / health.length) * 100)}%` : '—'} /></div>
    <section id="activity-stream" className="panel activity-panel"><header><h2>Latest activity</h2><div className="filters"><button className={filter === 'All' ? 'active-filter' : ''} onClick={() => setFilter('All')}>All</button><button className={filter === 'text' ? 'active-filter' : ''} onClick={() => setFilter('text')}>Text</button><button className={filter === 'event' ? 'active-filter' : ''} onClick={() => setFilter('event')}>Events</button></div></header><div>{visible.length ? visible.map(item => <ActivityCard item={item} key={item.id} />) : <div className="empty-state"><b>No collected observations</b><span>Run an update or add a source to begin.</span></div>}</div></section>
    <div className="right-rail"><ChangedPanel items={items} onViewAll={viewAll} /><TopicActivity items={items} /><LivePanel items={items} sources={sources} /><SourceHealth health={health} apiConnected={apiConnected} onViewSources={onViewSources} /></div>
    <Timeline items={items} />
  </main>
}

function CommandCenter({ items, health, workspace, apiConnected, onViewSources, analysis, onRebuildAnalysis }) {
  return <main className="dashboard-grid command-grid"><div className="metrics"><Metric value={workspace?.topics?.length || 0} label="Tracked topics" tone="cyan" delta="workspace" /><Metric value={items.length} label="Visible observations" tone="amber" delta="collected" /><Metric value={health.length} label="Configured sources" tone="cyan" delta="ready" /><Metric value={analysis?.entities?.length || 0} label="Graph entities" tone="green" delta={`${analysis?.clusters?.length || 0} clusters`} /></div><section className="panel activity-panel command-stream"><header><h2>Evidence stream</h2><span className="panel-subtitle">Collected records from the latest refresh</span></header>{items.slice(0, 10).map(item => <ActivityCard item={item} key={item.id} />)}</section><section className="panel alert-queue"><header><h2>Event suggestions</h2><span className="queue-count">{items.filter(item => item.observation_type === 'event').length}</span></header>{items.filter(item => item.observation_type === 'event').slice(0, 5).map(item => <button className="changed-row" key={item.id} onClick={() => window.open(item.url, '_blank', 'noopener,noreferrer')}><span>!</span><p><b>{item.title}</b><small>{item.published_at || item.collected_at}</small></p></button>)}{!items.some(item => item.observation_type === 'event') && <div className="empty-state"><span>No event suggestions collected. Synoptic has no alert subsystem yet.</span></div>}</section><section className="panel"><header><div><h2>Deterministic analysis</h2><span className="panel-subtitle">Explainable clusters and named entities from collected material</span></div><button className="secondary" onClick={onRebuildAnalysis}>Rebuild analysis</button></header><div className="provenance"><p><span className="status-dot healthy" />{analysis?.clusters?.length || 0} event clusters</p><p><span className="status-dot healthy" />{analysis?.entities?.length || 0} graph entities</p><p><span className="status-dot healthy" />{analysis?.relationships?.length || 0} entity relationships</p></div></section><Timeline items={items} /><SourceHealth health={health} apiConnected={apiConnected} onViewSources={onViewSources} /></main>
}

function ResearchDesk({ packet, query, setQuery, onRun, loading, error, onViewSources }) {
  const observations = packet?.observations || []
  const evidence = packet?.evidence || []
  const [activeSection, setActiveSection] = useState('question')
  const jump = id => document.getElementById(id)?.scrollIntoView({ behavior: 'smooth', block: 'start' })
  const nav = [['question', 'Question', 'research-question'], ['evidence', 'Evidence', 'research-evidence'], ['sources', 'Sources', null], ['timeline', 'Timeline', 'research-timeline']]
  return <main className="research-layout"><aside className="research-tree panel"><header><h2>Research</h2><span className="pill">Local</span></header>{nav.map(([key, label, target]) => <button className={activeSection === key ? 'selected' : ''} key={key} onClick={() => { setActiveSection(key); target ? jump(target) : onViewSources() }}>{key === 'question' ? '◇ ' : '◻ '}{label}</button>)}<div className="research-note">Research packets are built from indexed observations and linked evidence. No model is required.</div></aside><section className="research-main"><div className="crumbs">Workspace <span>›</span> Research question</div><div className="research-title"><div><span className="pill">Evidence packet</span><h2>Investigate what is changing</h2><small>{observations.length} observations · {evidence.length} linked evidence fragments</small></div></div><form id="research-question" className="research-query" onSubmit={event => { event.preventDefault(); onRun() }}><input value={query} onInput={event => setQuery(event.currentTarget.value)} placeholder="Ask a question about collected material" /><button className="primary" disabled={loading}>{loading ? 'Building…' : 'Build packet'}</button></form>{error && <div className="form-error">{error}</div>}<section className="answer-card panel"><div className="answer-label">DETERMINISTIC RESULT</div><p>{packet ? `The indexed evidence packet contains ${observations.length} matching observation${observations.length === 1 ? '' : 's'} and ${evidence.length} directly linked evidence fragment${evidence.length === 1 ? '' : 's'}. Review the originals below before drawing conclusions.` : 'Enter a question to build a bounded packet from the workspace evidence.'}</p><div className="citation-row"><span>▤ {observations.length} observations</span><span>◌ {evidence.length} evidence fragments</span></div></section><section id="research-evidence" className="panel evidence-panel"><header><h2>Selected observations</h2><span className="pill">Originals linked</span></header>{observations.length ? observations.map(item => <button className="evidence-row" key={item.id} onClick={() => window.open(item.url, '_blank', 'noopener,noreferrer')}><div className="evidence-icon">↗</div><div><b>{item.title}</b><small>{item.country || 'Location unknown'} · {item.language || 'Language unknown'} · {item.published_at || item.collected_at}</small><p>{item.summary}</p></div><span className="tag">{item.observation_type}</span></button>) : <div className="empty-state"><span>No observations selected yet.</span></div>}</section><section id="research-timeline" className="panel research-note"><b>Timeline</b><p>{observations.length ? 'Select an observation above to open its original source.' : 'Build a packet to create a timeline from collected observations.'}</p></section></section><aside className="source-inspector panel"><header><h2>Packet policy</h2></header><h3>Evidence boundary</h3><div className="provenance"><p><span className="status-dot healthy" />Only selected observations</p><p><span className="status-dot healthy" />Linked evidence only</p><p><span className="status-dot healthy" />Original source URLs retained</p></div><h3>Model use</h3><div className="reliability"><b>Optional</b><span>{packet?.model_input_policy || 'No model is used for normal search.'}</span></div></aside></main>
}

function App() {
  const [mode, setMode] = useState('world')
  const [items, setItems] = useState([])
  const [health, setHealth] = useState([])
  const [sources, setSources] = useState([])
  const [workspaceId, setWorkspaceId] = useState(null)
  const [workspaces, setWorkspaces] = useState([])
  const [apiConnected, setApiConnected] = useState(false)
  const [syncing, setSyncing] = useState(false)
  const [runtime, setRuntime] = useState({ mode: 'adaptive', label: 'Adaptive', reason: 'Assessing this device and connection' })
  const [showAddSource, setShowAddSource] = useState(false)
  const [editingSource, setEditingSource] = useState(null)
  const [search, setSearch] = useState('')
  const [searchResults, setSearchResults] = useState([])
  const [searchBusy, setSearchBusy] = useState(false)
  const [researchQuery, setResearchQuery] = useState('')
  const [researchPacket, setResearchPacket] = useState(null)
  const [researchLoading, setResearchLoading] = useState(false)
  const [researchError, setResearchError] = useState('')
  const [workspaceError, setWorkspaceError] = useState('')
  const [analysis, setAnalysis] = useState({ clusters: [], entities: [], relationships: [] })
  const [subsystemErrors, setSubsystemErrors] = useState({})
  const [manifestReport, setManifestReport] = useState(null)
  const [showWorkspaceDialog, setShowWorkspaceDialog] = useState(false)
  const fetchJson = async url => {
    try {
      const response = await fetch(url)
      const body = await response.json().catch(() => null)
      return { ok: response.ok, status: response.status, body, error: response.ok ? null : (body?.detail || `HTTP ${response.status}`) }
    } catch (error) {
      return { ok: false, status: 0, body: null, error: error.message }
    }
  }
  const applyApiData = (itemData, sourceData = sources) => setItems([...itemData].sort((a, b) => String(b.published_at || b.collected_at || '').localeCompare(String(a.published_at || a.collected_at || ''))).map(item => ({ ...item, source: sourceData.find(source => source.id === item.source_id)?.name || `Source ${item.source_id}`, time: item.published_at || item.collected_at, tags: item.matched_topics || [], priority: 'Normal', icon: '◇' })))
  const loadWorkspace = async id => {
    const resources = await Promise.all([
      ['items', `/api/workspaces/${id}/items`],
      ['source health', `/api/workspaces/${id}/sources/health`],
      ['sources', `/api/workspaces/${id}/sources`],
      ['clusters', `/api/workspaces/${id}/clusters`],
      ['entities', `/api/workspaces/${id}/entities`],
      ['relationships', `/api/workspaces/${id}/graph`],
    ].map(async ([name, url]) => [name, await fetchJson(url)]))
    const result = Object.fromEntries(resources)
    const errors = Object.fromEntries(resources.filter(([, value]) => !value.ok).map(([name, value]) => [name, value.error || `HTTP ${value.status}`]))
    setSubsystemErrors(errors)
    const loadedSources = result.sources.ok && Array.isArray(result.sources.body) ? result.sources.body : null
    if (loadedSources) setSources(loadedSources)
    if (result.items.ok && Array.isArray(result.items.body)) applyApiData(result.items.body, loadedSources || sources)
    if (result['source health'].ok && Array.isArray(result['source health'].body)) setHealth(result['source health'].body)
    setAnalysis({
      clusters: result.clusters.ok && Array.isArray(result.clusters.body) ? result.clusters.body : [],
      entities: result.entities.ok && Array.isArray(result.entities.body) ? result.entities.body : [],
      relationships: result.relationships.ok ? (result.relationships.body?.relationships || []) : [],
    })
    if (errors.items || errors['source health'] || errors.sources) throw new Error('Core Synoptic workspace data is unavailable; see the subsystem status details.')
  }
  const rebuildAnalysis = async () => { if (!workspaceId) return; try { const response = await fetch(`/api/workspaces/${workspaceId}/analysis/rebuild`, { method: 'POST' }); const body = await response.json().catch(() => ({})); if (!response.ok) throw new Error(body.detail || 'Analysis rebuild failed'); await loadWorkspace(workspaceId) } catch (error) { window.alert(error.message) } }
  const update = async () => { setSyncing(true); try { if (!workspaceId) throw new Error('No workspace is selected'); const response = await fetch(`/api/workspaces/${workspaceId}/ingest`, { method: 'POST' }); if (!response.ok) { const body = await response.json().catch(() => ({})); throw new Error(body.detail || 'Collection failed') } await loadWorkspace(workspaceId) } catch (error) { window.alert(error.message) } finally { setSyncing(false) } }
  const deleteSource = async (source) => { if (!window.confirm(`Delete ${source.name}? Collected items from this source will also be removed.`)) return; try { const response = await fetch(`/api/workspaces/${workspaceId}/sources/${source.id}`, { method: 'DELETE' }); if (!response.ok) throw new Error('Could not delete source'); await loadWorkspace(workspaceId) } catch (error) { window.alert(error.message) } }
  const addCatalogSource = async source => { try { const response = await fetch(`/api/workspaces/${workspaceId}/sources`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ name: source.name, url: source.url, kind: source.kind, publisher_country: source.publisher_country, languages: source.languages, coverage_countries: source.coverage_countries, source_category: source.source_category, source_family: source.source_family, data_role: source.data_role, modality: source.modality, access_mode: source.access_mode, public_access: source.public_access, requires_api_key: source.requires_api_key, license_notes: source.license_notes || '', primary_source: source.primary_source }) }); const body = await response.json().catch(() => ({})); if (!response.ok) throw new Error(body.detail || 'Could not add catalog source'); await loadWorkspace(workspaceId) } catch (error) { window.alert(error.message) } }
  const importOpml = async (event) => { const file = event.currentTarget.files?.[0]; if (!file || !workspaceId) return; try { const data = new FormData(); data.append('file', file); const response = await fetch(`/api/workspaces/${workspaceId}/sources/import-opml`, { method: 'POST', body: data }); const body = await response.json().catch(() => ({})); if (!response.ok) throw new Error(body.detail || 'OPML import failed'); await loadWorkspace(workspaceId) } catch (error) { window.alert(error.message) } finally { event.currentTarget.value = '' } }
  const importFile = async (event) => { const file = event.currentTarget.files?.[0]; if (!file || !workspaceId) return; try { const data = new FormData(); data.append('file', file); const response = await fetch(`/api/workspaces/${workspaceId}/imports/file`, { method: 'POST', body: data }); const body = await response.json().catch(() => ({})); if (!response.ok) throw new Error(body.detail || 'File import failed'); await loadWorkspace(workspaceId); window.alert(`Imported ${body.inserted || 0} observation${body.inserted === 1 ? '' : 's'} from ${file.name}.`) } catch (error) { window.alert(error.message) } finally { event.currentTarget.value = '' } }
  const importSourceManifest = async event => {
    const input = event.currentTarget
    const file = input.files?.[0]
    if (!file || !workspaceId) return
    setManifestReport(null)
    try {
      const text = await file.text()
      let records = []
      const errors = []
      const extension = file.name.toLowerCase().split('.').pop()
      if (extension === 'opml' || extension === 'xml') {
        const document = new DOMParser().parseFromString(text, 'application/xml')
        if (document.querySelector('parsererror')) errors.push({ message: 'The XML/OPML document could not be parsed.' })
        records = [...document.querySelectorAll('outline[xmlUrl], outline[url]')].map(node => ({
          name: node.getAttribute('text') || node.getAttribute('title') || 'Imported source',
          url: node.getAttribute('xmlUrl') || node.getAttribute('url'),
          kind: 'rss',
        }))
      } else if (extension === 'json') {
        try {
          const parsed = JSON.parse(text)
          records = Array.isArray(parsed) ? parsed : (parsed.sources || parsed.records || [])
          if (!Array.isArray(records)) errors.push({ message: 'JSON must contain an array or a sources/records array.' })
        } catch { errors.push({ message: 'The JSON manifest could not be parsed.' }) }
      } else {
        const parsed = recordsFromCsv(text)
        records = parsed.records
        errors.push(...parsed.errors)
      }
      const normalized = records.map((record, index) => normalizeSourceRecord(record, index + 1)).reduce((acc, item) => {
        if (item.record) acc.records.push(item.record)
        else acc.errors.push(item.error)
        return acc
      }, { records: [], errors })
      if (!normalized.records.length) {
        setManifestReport({ imported: 0, failed: normalized.errors.length || 1, total: 0, errors: normalized.errors.length ? normalized.errors : [{ message: 'No valid HTTP(S) source records were found.' }] })
        return
      }
      const results = []
      for (const record of normalized.records) {
        try {
          const response = await fetch(`/api/workspaces/${workspaceId}/sources`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
              name: record.name,
              url: record.url,
              kind: ['rss', 'webpage', 'gdelt', 'google_news', 'usgs', 'gdacs', 'reliefweb', 'json_api', 'auto', 'csv', 'xml', 'cap', 'sitemap', 'text', 'markdown', 'json'].includes(record.kind) ? record.kind : 'auto',
              modality: record.modality || 'text',
              source_family: record.source_family || 'other',
              data_role: record.data_role || 'observation',
              access_mode: record.access_mode || 'public',
              source_category: record.source_category || 'unknown',
              languages: Array.isArray(record.languages) ? record.languages : [],
              coverage_countries: Array.isArray(record.coverage_countries) ? record.coverage_countries : [],
              public_access: record.public_access !== false,
              requires_api_key: Boolean(record.requires_api_key),
              primary_source: Boolean(record.primary_source),
              refresh_interval_minutes: Number(record.refresh_interval_minutes) || 60,
            }),
          })
          const body = await response.json().catch(() => ({}))
          results.push(response.ok ? { ok: true } : { ok: false, message: body.detail || `HTTP ${response.status}` })
        } catch (error) {
          results.push({ ok: false, message: error.message })
        }
      }
      await loadWorkspace(workspaceId).catch(() => {})
      const failed = results.filter(result => !result.ok)
      setManifestReport({
        imported: results.length - failed.length,
        failed: failed.length + normalized.errors.length,
        total: results.length,
        errors: [...normalized.errors, ...failed.map((item, index) => ({ row: index + 1, message: item.message }))],
      })
    } catch (error) {
      setManifestReport({ imported: 0, failed: 1, total: 0, errors: [{ message: error.message }] })
    } finally {
      input.value = ''
    }
  }
  const performSearch = async () => { if (!workspaceId || !search.trim()) return; setSearchBusy(true); try { const response = await fetch(`/api/workspaces/${workspaceId}/search?q=${encodeURIComponent(search.trim())}`); const body = await response.json().catch(() => []); if (!response.ok) throw new Error(body.detail || 'Search failed'); setSearchResults(body) } catch (error) { setSearchResults([]); window.alert(error.message) } finally { setSearchBusy(false) } }
  const buildResearchPacket = async () => { if (!workspaceId || !researchQuery.trim()) return; setResearchLoading(true); setResearchError(''); try { const response = await fetch(`/api/workspaces/${workspaceId}/research/packet?q=${encodeURIComponent(researchQuery.trim())}`); const body = await response.json(); if (!response.ok) throw new Error(body.detail || 'Could not build research packet'); setResearchPacket(body) } catch (error) { setResearchError(error.message) } finally { setResearchLoading(false) } }
  const selectWorkspace = async id => { setWorkspaceId(id); setResearchPacket(null); setSearchResults([]); await loadWorkspace(id) }
  const createWorkspace = async workspace => { setWorkspaces(current => [workspace, ...current]); setShowWorkspaceDialog(false); setApiConnected(true); await selectWorkspace(workspace.id) }
  useEffect(() => { document.title = `Synoptic — ${mode === 'world' ? 'World View' : mode === 'command' ? 'Command Center' : mode === 'sources' ? 'Sources' : 'Research Desk'}` }, [mode])
  useEffect(() => {
    const connection = navigator.connection || navigator.mozConnection || navigator.webkitConnection
    const memory = navigator.deviceMemory || 8
    const cores = navigator.hardwareConcurrency || 4
    const slowNetwork = connection && (connection.saveData || ['slow-2g', '2g'].includes(connection.effectiveType))
    const constrainedDevice = memory <= 2 || cores <= 2 || window.innerWidth < 760
    if (navigator.onLine === false) setRuntime({ mode: 'offline', label: 'Offline unavailable', reason: 'No network connection; only the static application shell may be cached; workspace data and updates require the API' })
    else if (slowNetwork || constrainedDevice) setRuntime({ mode: 'lite', label: 'Adaptive lite', reason: 'Reduced media and refresh frequency based on available resources' })
    else setRuntime({ mode: 'full', label: 'Adaptive full', reason: 'Device and network support full presentation mode' })
  }, [])
  useEffect(() => { (async () => { try { const response = await fetch('/api/workspaces'); if (!response.ok) throw new Error('Synoptic API is unavailable'); const availableWorkspaces = await response.json(); if (!availableWorkspaces.length) throw new Error('No workspace is available'); setApiConnected(true); setWorkspaces(availableWorkspaces); setWorkspaceId(availableWorkspaces[0].id); await loadWorkspace(availableWorkspaces[0].id); setWorkspaceError('') } catch (error) { setApiConnected(false); setWorkspaceError(error.message) } })() }, [])
  const currentWorkspace = workspaces.find(item => item.id === workspaceId)
  return <div className={`app-shell runtime-${runtime.mode}`}><Sidebar mode={mode} setMode={setMode} onAddSource={() => setShowAddSource(true)} workspaces={workspaces} workspaceId={workspaceId} onSelectWorkspace={selectWorkspace} onCreateWorkspace={() => setShowWorkspaceDialog(true)} /><div className="main-shell"><Header mode={mode} setMode={setMode} onUpdate={update} syncing={syncing} onAddSource={() => setShowAddSource(true)} workspaceId={workspaceId} workspaceName={currentWorkspace?.name} apiConnected={apiConnected} runtime={{ ...runtime, reason: apiConnected ? 'Connected to Synoptic API' : runtime.reason }} search={search} setSearch={value => { setSearch(value); if (!value) setSearchResults([]) }} onSearch={performSearch} searchBusy={searchBusy} />{search && mode !== 'sources' && <SearchResults results={searchResults.map(item => ({ ...item, summary: item.summary || 'No summary available.' }))} query={search} onClose={() => { setSearch(''); setSearchResults([]) }} />}{workspaceError && <div className="runtime-banner runtime-error">{workspaceError}</div>}<SubsystemStatus errors={subsystemErrors} /><ManifestReport report={manifestReport} />{runtime.mode !== 'full' && runtime.mode !== 'adaptive' && <div className="runtime-banner">{runtime.mode === 'offline' ? 'Offline status detected. The static application shell may be available, but workspace data and updates are unavailable without the API. No updates are queued.' : 'Adaptive presentation: reducing media, animation, and refresh traffic for this device or connection.'}</div>}{mode === 'world' && <WorldView items={items} health={health} sources={sources} apiConnected={apiConnected} onViewSources={() => setMode('sources')} />}{mode === 'command' && <CommandCenter items={items} health={health} workspace={currentWorkspace} apiConnected={apiConnected} analysis={analysis} onRebuildAnalysis={rebuildAnalysis} onViewSources={() => setMode('sources')} />}{mode === 'research' && <ResearchDesk packet={researchPacket} query={researchQuery} setQuery={setResearchQuery} onRun={buildResearchPacket} loading={researchLoading} error={researchError} onViewSources={() => setMode('sources')} />}{mode === 'sources' && <SourcesView sources={sources} workspaceId={workspaceId} onAddSource={() => setShowAddSource(true)} onEdit={source => setEditingSource(source)} onDelete={deleteSource} onImport={importOpml} onImportManifest={importSourceManifest} onImportFile={importFile} onCatalogAdd={addCatalogSource} />}{(showAddSource || editingSource) && workspaceId && <AddSourceDialog workspaceId={workspaceId} existing={editingSource} onClose={() => { setShowAddSource(false); setEditingSource(null) }} onSaved={() => { setShowAddSource(false); setEditingSource(null); loadWorkspace(workspaceId); setMode('sources') }} />}{showWorkspaceDialog && <WorkspaceDialog onClose={() => setShowWorkspaceDialog(false)} onSaved={createWorkspace} />}</div></div>
}

render(<App />, document.getElementById('root'))

