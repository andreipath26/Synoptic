import { useEffect, useState } from 'preact/hooks'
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
      <div className="activity-title-row"><h3>{item.title}</h3><Priority value={item.priority} /></div>
      <p>{item.text}</p>
      <div className="tag-row">{item.tags.map(tag => <span className="tag" key={tag}>{tag}</span>)}</div>
      <div className="item-actions"><button>▤ Evidence (4)</button><button>↗ Original link</button><button className="bookmark">♡</button></div>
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

function ChangedPanel() {
  return <section className="panel changed-panel">
    <header><h2>What changed</h2><button className="text-button">View all →</button></header>
    {[['+', '3 new items in', 'Vulnerability'], ['↻', '2 updated items in', 'Threat Actor'], ['+', '1 new item in', 'Malware'], ['↻', '1 updated item in', 'Advisory']].map(([symbol, text, topic]) => <div className="changed-row" key={topic}><span>{symbol}</span><p>{text} <b>{topic}</b></p></div>)}
  </section>
}

function TopicActivity() {
  const bars = [['Vulnerability', 92, '18'], ['Malware', 65, '11'], ['Threat Actor', 43, '7'], ['Advisory', 32, '5'], ['Other', 19, '3']]
  return <section className="panel topic-panel">
    <header><h2>Topic activity</h2><button className="select-button">Last 7 days⌄</button></header>
    <div className="bars">{bars.map(([name, width, count]) => <div className="bar-row" key={name}><span>{name}</span><div><i style={{ width: `${width}%` }} /></div><b>{count}</b></div>)}</div>
  </section>
}

function LivePanel() {
  return <section className="panel live-panel">
    <header><h2>Live sources</h2><span className="live-dot"><i /> Live</span></header>
    <div className="live-preview"><span className="live-badge">LIVE</span><div className="play">▶</div><div className="live-caption"><b>Global news and analysis</b><small>Official source · Open live page ↗</small></div></div>
    <div className="live-footer"><span>Audio available</span><button>Switch source</button></div>
  </section>
}

function Timeline() {
  return <section className="panel timeline-panel">
    <header><h2>Timeline — key developments</h2><div className="segmented"><button className="active">24h</button><button>3d</button><button>7d</button><button>30d</button></div></header>
    <div className="timeline"><div className="timeline-line" />{[['08:00','Initial report'],['10:41','Advisory updated'],['12:07','New campaign'],['14:26','Exploit reported'],['16:00','Latest activity']].map(([time,label], i) => <div className={`timeline-event e${i}`} key={time}><span className="timeline-dot" /><small>{time}</small><b>{label}</b></div>)}</div>
  </section>
}

function Sidebar({ mode, setMode, onAddSource, workspaces, workspaceId, onSelectWorkspace, onCreateWorkspace }) {
  const items = [['⌂', 'Workspace', 'world'], ['⌁', 'Monitor', 'command'], ['⌕', 'Research', 'research'], ['▤', 'Sources', 'sources'], ['▱', 'Collections'], ['◇', 'Projects'], ['♧', 'Alerts'], ['▣', 'Reports'], ['⚙', 'Settings']]
  const activeWorkspace = workspaces.find(workspace => workspace.id === workspaceId)
  return <aside className="sidebar">
    <div className="brand"><span className="brand-mark">◇</span><div><b>Synoptic</b><small>See what matters.</small></div></div>
    <label className="workspace-select"><span className="workspace-mark">◇</span><div><b>{activeWorkspace?.name || 'Select workspace'}</b><small>Workspace</small></div><select aria-label="Select workspace" value={workspaceId || ''} onChange={event => onSelectWorkspace(Number(event.currentTarget.value))}>{workspaces.map(workspace => <option value={workspace.id} key={workspace.id}>{workspace.name}</option>)}</select></label>
    <nav>{items.map(([icon, label, destination]) => <button className={destination === mode ? 'active' : ''} key={label} onClick={() => destination && setMode(destination)}><Icon>{icon}</Icon>{label}{label === 'Alerts' && <span className="nav-count">12</span>}</button>)}</nav>
    <div className="sidebar-section"><small>WORKSPACES</small>{workspaces.slice(0, 5).map((workspace, index) => <button key={workspace.id} onClick={() => onSelectWorkspace(workspace.id)}><span className={`workspace-bullet ${['cyan', 'purple', 'amber', 'green', 'cyan'][index]}`} />{workspace.name}</button>)}<button className="new-workspace-link" onClick={onCreateWorkspace}>＋ New workspace</button></div>
    <button className="add-source" onClick={onAddSource}><span>＋</span> Add source</button>
    <div className="sidebar-bottom"><span className="status-dot healthy" /><span>System operational</span><small>v0.1.0</small></div>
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
  const [result, setResult] = useState('')
  const run = async (text) => { if (!workspaceId || !text.trim()) return; const response = await fetch(`/api/workspaces/${workspaceId}/commands`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ text }) }); const body = await response.json(); setResult(body.status === 'ok' ? `Executed: ${body.command}` : body.explanation || body.status) }
  const listen = () => { const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition; if (!SpeechRecognition) { setResult('Browser speech recognition is unavailable. Type the command in the search box.'); return } const recognition = new SpeechRecognition(); recognition.lang = navigator.language || 'en-US'; recognition.interimResults = true; recognition.onstart = () => { setListening(true); setResult('') }; recognition.onresult = event => { const text = Array.from(event.results).map(item => item[0].transcript).join(''); setTranscript(text); if (event.results[event.results.length - 1].isFinal) run(text) }; recognition.onerror = () => { setListening(false); setResult('Speech recognition failed; no audio was stored.') }; recognition.onend = () => setListening(false); recognition.start() }
  return <div className="voice-command"><button className={`voice-button ${listening ? 'listening' : ''}`} onClick={listen} aria-label="Speak a command">{listening ? '●' : '🎙'}</button>{transcript && <span className="voice-transcript" title={result}>{transcript}</span>}</div>
}

function SearchResults({ results, query, onClose }) {
  if (!query) return null
  return <section className="search-results panel"><header><h2>Search results</h2><button className="text-button" onClick={onClose}>Close</button></header>{results.length ? results.map(item => <article className="search-result" key={item.id}><b>{item.title}</b><small>{item.country || 'Unknown location'} · {item.language || 'Unknown language'} · {item.observation_type}</small><p>{item.summary}</p></article>) : <div className="empty-state"><span>No indexed observations matched “{query}”.</span></div>}</section>
}

function Header({ mode, setMode, onUpdate, syncing, runtime, onAddSource, workspaceId, search, setSearch, onSearch, searchBusy }) {
  return <>
    <header className="topbar"><div className="search"><Icon>⌕</Icon><input value={search} onInput={event => setSearch(event.currentTarget.value)} onKeyDown={event => { if (event.key === 'Enter') onSearch() }} placeholder="Search collected observations…" aria-label="Search collected observations" /><kbd>↵</kbd>{searchBusy && <span className="search-status">Searching…</span>}<VoiceCommand workspaceId={workspaceId} /></div><div className="top-actions"><span className={`runtime-badge ${runtime.mode}`} title={runtime.reason}>{runtime.label}</span><span className="synced"><i /> {runtime.mode === 'offline' ? 'Offline' : 'Ready'}</span><button aria-label="Notifications">♧<span className="notification-dot" /></button><button className="avatar">AR</button><span>⌄</span></div></header>
    <div className="workspace-head"><div><div className="eyebrow">USER-DEFINED MONITORING WORKSPACE</div><h1>{mode === 'sources' ? 'Sources' : 'Open Source Security'}</h1><p>{mode === 'sources' ? 'Manage, test, and export the sources feeding this workspace.' : 'See what matters across your selected sources.'}</p></div><div className="workspace-actions">{mode === 'sources' && <button className="secondary" onClick={onAddSource}>＋ Add source</button>}<button className="primary" onClick={onUpdate}>{syncing ? '↻ Updating…' : '↻ Run update'}</button></div></div>
    <div className="mode-tabs" role="tablist">{[['command','Command Center','Maximum situational awareness and information density'],['research','Research Desk','Deep investigation, analysis, and writing'],['world','Modular World View','A flexible, configurable overview that becomes your workspace'],['sources','Sources','Ingestion, provenance, and source health']].map(([key, label, hint], index) => <button key={key} className={mode === key ? 'active' : ''} onClick={() => setMode(key)} role="tab" aria-selected={mode === key}><span className="mode-letter">{String.fromCharCode(65 + index)}</span><b>{label}</b><small>{hint}</small></button>)}</div>
  </>
}

function SourcesView({ sources, workspaceId, onAddSource, onEdit, onDelete, onImport }) {
  return <main className="sources-layout"><section className="panel source-manager"><header><div><h2>Connected sources</h2><small>{sources.length} configured · free/public sources first</small></div><div className="source-manager-actions"><label className="secondary import-button">Import OPML<input type="file" accept=".opml,.xml,text/xml,application/xml" onChange={onImport} /></label><button className="secondary" onClick={() => window.open(`/api/workspaces/${workspaceId}/sources.opml`, '_blank')}>Export OPML</button><button className="primary" onClick={onAddSource}>＋ Add source</button></div></header>{sources.length === 0 && <div className="empty-state"><b>No sources yet</b><span>Add an RSS feed, webpage, or public source URL to begin collecting observations.</span><button className="primary" onClick={onAddSource}>Add your first source</button></div>}{sources.map(source => <div className="managed-source" key={source.id}><span className={`status-dot ${source.consecutive_failures ? 'degraded' : 'healthy'}`} /><div className="managed-source-main"><b>{source.name}</b><small>{source.kind.toUpperCase()} · {source.url}</small><div className="source-tags">{source.publisher_country && <span className="tag">Publisher: {source.publisher_country}</span>}{(source.languages || []).slice(0, 3).map(language => <span className="tag" key={language}>{language}</span>)}{source.primary_source && <span className="tag primary-tag">Primary</span>}</div></div><div className="managed-source-meta"><span>{source.last_success_at ? 'Healthy' : source.last_error ? 'Needs attention' : 'Not checked'}</span><small>{source.consecutive_failures ? `${source.consecutive_failures} failures` : source.coverage_countries?.length ? `Covers ${source.coverage_countries.length} countries` : `Every ${source.refresh_interval_minutes || 60} min`}</small>{source.next_attempt_at && <small>Next: {source.next_attempt_at}</small>}</div><div className="managed-source-actions"><button className="text-button" onClick={() => onEdit(source)}>Edit</button><button className="text-button danger" onClick={() => onDelete(source)}>Delete</button></div></div>)}</section></main>
}

function AddSourceDialog({ workspaceId, existing, onClose, onSaved }) {
  const [name, setName] = useState(existing?.name || '')
  const [url, setUrl] = useState(existing?.url || '')
  const [kind, setKind] = useState(existing?.kind || 'rss')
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
  const save = async (event) => { event.preventDefault(); setError(''); try { const google = kind === 'google_news' && !existing; const path = google ? `/api/workspaces/${workspaceId}/sources/google-news` : existing ? `/api/workspaces/${workspaceId}/sources/${existing.id}` : `/api/workspaces/${workspaceId}/sources`; const payload = google ? { query: googleQuery, language: googleLanguage, country: googleCountry, refresh_interval_minutes: Number(refreshInterval) } : { name, url, kind, publisher_country: publisherCountry || null, languages: languages.split(',').map(value => value.trim()).filter(Boolean), coverage_countries: coverageCountries.split(',').map(value => value.trim()).filter(Boolean), source_category: sourceCategory, primary_source: primarySource, refresh_interval_minutes: Number(refreshInterval) }; const response = await fetch(path, { method: existing ? 'PATCH' : 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) }); if (!response.ok) { const body = await response.json().catch(() => ({})); throw new Error(body.detail || 'Could not save source') } onSaved() } catch (err) { setError(err.message) } }
  const discover = async () => { setError(''); setDiscovering(true); try { const response = await fetch(`/api/discover?url=${encodeURIComponent(url)}`); const body = await response.json(); if (!response.ok) throw new Error(body.detail || 'Discovery failed'); setSuggestions(body.feeds || []) } catch (err) { setError(err.message) } finally { setDiscovering(false) } }
  return <div className="dialog-backdrop" role="presentation"><form className="source-dialog panel" onSubmit={save}><header><h2>{existing ? 'Edit source' : 'Add source'}</h2><button type="button" className="text-button" onClick={onClose}>Close</button></header>{kind !== 'google_news' && <><label>Name<input value={name} onInput={e => setName(e.currentTarget.value)} placeholder="Example: BBC World" required /></label><label>Public URL<div className="discover-row"><input type="url" value={url} onInput={e => setUrl(e.currentTarget.value)} placeholder="https://example.org" required /><button type="button" className="secondary" onClick={discover} disabled={discovering}>{discovering ? '…' : 'Discover'}</button></div></label>{suggestions.length > 0 && <div className="suggestions"><small>Discovered feeds</small>{suggestions.map(feed => <button type="button" key={feed.url} onClick={() => { setUrl(feed.url); setKind('rss') }}>{feed.url}</button>)}</div>}</>}<label>Source type<select value={kind} onChange={e => setKind(e.currentTarget.value)}><option value="rss">RSS / Atom feed</option><option value="webpage">Webpage</option><option value="gdelt">GDELT event export</option><option value="google_news">Google News search feed</option></select></label>{kind === 'google_news' && !existing && <><label>Search query<input value={googleQuery} onInput={e => setGoogleQuery(e.currentTarget.value)} placeholder="e.g. flood response" required /></label><label>Language code<input value={googleLanguage} onInput={e => setGoogleLanguage(e.currentTarget.value.toLowerCase())} placeholder="en" maxLength="10" required /></label><label>Country code<input value={googleCountry} onInput={e => setGoogleCountry(e.currentTarget.value.toUpperCase())} placeholder="US" maxLength="3" required /></label></>}<label>Refresh interval (minutes)<input type="number" min="1" max="10080" value={refreshInterval} onInput={e => setRefreshInterval(e.currentTarget.value)} required /></label><div className="source-metadata-heading">Global coverage metadata</div><label>Publisher country (ISO code)<input value={publisherCountry} onInput={e => setPublisherCountry(e.currentTarget.value.toUpperCase())} placeholder="e.g. KE, BR, JP" maxLength="3" /></label><label>Languages (comma-separated)<input value={languages} onInput={e => setLanguages(e.currentTarget.value)} placeholder="e.g. sw, en" /></label><label>Covered countries (comma-separated)<input value={coverageCountries} onInput={e => setCoverageCountries(e.currentTarget.value)} placeholder="e.g. KE, UG, TZ" /></label><label>Source category<select value={sourceCategory} onChange={e => setSourceCategory(e.currentTarget.value)}><option value="unknown">Unknown</option><option value="local_media">Local media</option><option value="official">Official / government</option><option value="ngo">NGO / humanitarian</option><option value="research">Research / academic</option><option value="community">Community / independent</option><option value="repository">Repository / technical</option></select></label><label className="checkbox-row"><input type="checkbox" checked={primarySource} onChange={e => setPrimarySource(e.currentTarget.checked)} /> Treat as a primary source where applicable</label>{error && <div className="form-error">{error}</div>}<footer><button type="button" className="secondary" onClick={onClose}>Cancel</button><button className="primary">{existing ? 'Save changes' : 'Add source'}</button></footer></form></div>
}

function WorldView({ items, health, apiConnected, onViewSources }) {
  return <main className="dashboard-grid world-grid">
    <div className="metrics"><Metric value={items.length} label="Visible" tone="cyan" delta="now" /><Metric value={items.filter(item => item.priority !== 'Normal').length} label="Important" tone="amber" delta="review" /><Metric value={items.length} label="Collected" tone="cyan" delta="total" /><Metric value={health.filter(source => !source.consecutive_failures).length} label="Sources healthy" tone="green" delta={health.length ? `${Math.round((health.filter(source => !source.consecutive_failures).length / health.length) * 100)}%` : '—'} /></div>
    <section className="panel activity-panel"><header><h2>Latest activity</h2><div className="filters"><button>All topics⌄</button><button>All priorities⌄</button><button>•••</button></div></header><div>{items.map((item, index) => <ActivityCard item={item} key={index} />)}</div><button className="load-more">Load more activity ↓</button></section>
    <div className="right-rail"><ChangedPanel /><TopicActivity /><LivePanel /><SourceHealth health={health} apiConnected={apiConnected} onViewSources={onViewSources} /></div>
    <Timeline />
  </main>
}

function CommandCenter({ items, health, apiConnected, onViewSources }) {
  return <main className="dashboard-grid command-grid"><div className="metrics"><Metric value="—" label="Tracked topics" tone="cyan" delta="workspace" /><Metric value={items.length} label="Visible observations" tone="amber" delta="live" /><Metric value={health.length} label="Configured sources" tone="cyan" delta="ready" /><Metric value={items.length} label="Collected items" tone="green" delta="now" /></div><section className="panel activity-panel command-stream"><header><h2>Evidence stream</h2><div className="filters"><button className="active-filter">All</button><button>News</button><button>OSINT</button><button>Gov</button><button>Docs</button></div></header>{items.slice(0, 3).map((item, index) => <ActivityCard item={item} key={index} />)}</section><section className="panel alert-queue"><header><h2>Event / alert queue</h2><span className="queue-count">None</span></header><div className="empty-state"><span>No alerts are configured yet.</span></div></section><Timeline /><SourceHealth health={health} apiConnected={apiConnected} onViewSources={onViewSources} /></main>
}

function ResearchDesk({ packet, query, setQuery, onRun, loading, error }) {
  const observations = packet?.observations || []
  const evidence = packet?.evidence || []
  return <main className="research-layout"><aside className="research-tree panel"><header><h2>Research</h2><span className="pill">Local</span></header>{['Question','Evidence','Sources','Timeline'].map((x, i) => <button className={i === 0 ? 'selected' : ''} key={x}>{i === 0 ? '◇ ' : '◻ '}{x}</button>)}<div className="research-note">Research packets are built from indexed observations and linked evidence. No model is required.</div></aside><section className="research-main"><div className="crumbs">Workspace <span>›</span> Research question</div><div className="research-title"><div><span className="pill">Evidence packet</span><h2>Investigate what is changing</h2><small>{observations.length} observations · {evidence.length} linked evidence fragments</small></div></div><form className="research-query" onSubmit={event => { event.preventDefault(); onRun() }}><input value={query} onInput={event => setQuery(event.currentTarget.value)} placeholder="Ask a question about collected material" /><button className="primary" disabled={loading}>{loading ? 'Building…' : 'Build packet'}</button></form>{error && <div className="form-error">{error}</div>}<section className="answer-card panel"><div className="answer-label">DETERMINISTIC RESULT</div><p>{packet ? `The indexed evidence packet contains ${observations.length} matching observation${observations.length === 1 ? '' : 's'} and ${evidence.length} directly linked evidence fragment${evidence.length === 1 ? '' : 's'}. Review the originals below before drawing conclusions.` : 'Enter a question to build a bounded packet from the workspace evidence.'}</p><div className="citation-row"><span>▤ {observations.length} observations</span><span>◌ {evidence.length} evidence fragments</span></div></section><section className="panel evidence-panel"><header><h2>Selected observations</h2><span className="pill">Originals linked</span></header>{observations.length ? observations.map(item => <div className="evidence-row" key={item.id}><div className="evidence-icon">◇</div><div><b>{item.title}</b><small>{item.country || 'Location unknown'} · {item.language || 'Language unknown'} · {item.published_at || item.collected_at}</small><p>{item.summary}</p></div><span className="tag">{item.observation_type}</span></div>) : <div className="empty-state"><span>No observations selected yet.</span></div>}</section></section><aside className="source-inspector panel"><header><h2>Packet policy</h2></header><h3>Evidence boundary</h3><div className="provenance"><p><span className="status-dot healthy" />Only selected observations</p><p><span className="status-dot healthy" />Linked evidence only</p><p><span className="status-dot healthy" />Original source URLs retained</p></div><h3>Model use</h3><div className="reliability"><b>Optional</b><span>{packet?.model_input_policy || 'No model is used for normal search.'}</span></div></aside></main>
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
  const [showWorkspaceDialog, setShowWorkspaceDialog] = useState(false)
  const applyApiData = (itemData, sourceData = sources) => setItems(itemData.map(item => ({ ...item, source: sourceData.find(source => source.id === item.source_id)?.name || `Source ${item.source_id}`, time: item.published_at || item.collected_at, tags: item.matched_topics, priority: 'Normal', icon: '◇' })))
  const loadWorkspace = async (id) => { const [itemResponse, healthResponse, sourceResponse] = await Promise.all([fetch(`/api/workspaces/${id}/items`), fetch(`/api/workspaces/${id}/sources/health`), fetch(`/api/workspaces/${id}/sources`)]); const loadedSources = sourceResponse.ok ? await sourceResponse.json() : []; if (sourceResponse.ok) setSources(loadedSources); if (itemResponse.ok) applyApiData(await itemResponse.json(), loadedSources); if (healthResponse.ok) setHealth(await healthResponse.json()) }
  const update = async () => { setSyncing(true); try { if (workspaceId) { await fetch(`/api/workspaces/${workspaceId}/ingest`, { method: 'POST' }); await loadWorkspace(workspaceId) } else { const response = await fetch('/api/workspaces/1/items'); if (response.ok) applyApiData(await response.json()) } } catch { /* Demo data keeps the dashboard usable without the API. */ } finally { setTimeout(() => setSyncing(false), 500) } }
  const deleteSource = async (source) => { if (!window.confirm(`Delete ${source.name}? Collected items from this source will also be removed.`)) return; await fetch(`/api/workspaces/${workspaceId}/sources/${source.id}`, { method: 'DELETE' }); await loadWorkspace(workspaceId) }
  const importOpml = async (event) => { const file = event.currentTarget.files?.[0]; if (!file || !workspaceId) return; const response = await fetch(`/api/workspaces/${workspaceId}/sources/import-opml`, { method: 'POST', body: (() => { const data = new FormData(); data.append('file', file); return data })() }); if (response.ok) await loadWorkspace(workspaceId); event.currentTarget.value = '' }
  const performSearch = async () => { if (!workspaceId || !search.trim()) return; setSearchBusy(true); try { const response = await fetch(`/api/workspaces/${workspaceId}/search?q=${encodeURIComponent(search.trim())}`); if (!response.ok) throw new Error('Search failed'); setSearchResults(await response.json()) } finally { setSearchBusy(false) } }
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
    if (navigator.onLine === false) setRuntime({ mode: 'offline', label: 'Offline cache', reason: 'No network connection; using cached and local data' })
    else if (slowNetwork || constrainedDevice) setRuntime({ mode: 'lite', label: 'Adaptive lite', reason: 'Reduced media and refresh frequency based on available resources' })
    else setRuntime({ mode: 'full', label: 'Adaptive full', reason: 'Device and network support full presentation mode' })
  }, [])
  useEffect(() => { (async () => { try { const response = await fetch('/api/workspaces'); if (!response.ok) return; const availableWorkspaces = await response.json(); if (availableWorkspaces.length) { setApiConnected(true); setWorkspaces(availableWorkspaces); setWorkspaceId(availableWorkspaces[0].id); await loadWorkspace(availableWorkspaces[0].id) } } catch { setApiConnected(false) } })() }, [])
  return <div className={`app-shell runtime-${runtime.mode}`}><Sidebar mode={mode} setMode={setMode} onAddSource={() => setShowAddSource(true)} workspaces={workspaces} workspaceId={workspaceId} onSelectWorkspace={selectWorkspace} onCreateWorkspace={() => setShowWorkspaceDialog(true)} /><div className="main-shell"><Header mode={mode} setMode={setMode} onUpdate={update} syncing={syncing} onAddSource={() => setShowAddSource(true)} workspaceId={workspaceId} runtime={{ ...runtime, reason: apiConnected ? 'Connected to Synoptic API' : runtime.reason }} search={search} setSearch={value => { setSearch(value); if (!value) setSearchResults([]) }} onSearch={performSearch} searchBusy={searchBusy} />{search && mode !== 'sources' && <SearchResults results={searchResults.map(item => ({ ...item, summary: item.summary || 'No summary available.' }))} query={search} onClose={() => { setSearch(''); setSearchResults([]) }} />}{runtime.mode !== 'full' && runtime.mode !== 'adaptive' && <div className="runtime-banner">{runtime.mode === 'offline' ? 'Offline mode: showing cached material and queuing updates.' : 'Adaptive mode: reducing media, animation, and refresh traffic for this device or connection.'}</div>}{mode === 'world' && <WorldView items={items} health={health} apiConnected={apiConnected} onViewSources={() => setMode('sources')} />}{mode === 'command' && <CommandCenter items={items} health={health} apiConnected={apiConnected} onViewSources={() => setMode('sources')} />}{mode === 'research' && <ResearchDesk packet={researchPacket} query={researchQuery} setQuery={setResearchQuery} onRun={buildResearchPacket} loading={researchLoading} error={researchError} />}{mode === 'sources' && <SourcesView sources={sources} workspaceId={workspaceId} onAddSource={() => setShowAddSource(true)} onEdit={source => setEditingSource(source)} onDelete={deleteSource} onImport={importOpml} />}{(showAddSource || editingSource) && workspaceId && <AddSourceDialog workspaceId={workspaceId} existing={editingSource} onClose={() => { setShowAddSource(false); setEditingSource(null) }} onSaved={() => { setShowAddSource(false); setEditingSource(null); loadWorkspace(workspaceId); setMode('sources') }} />}{showWorkspaceDialog && <WorkspaceDialog onClose={() => setShowWorkspaceDialog(false)} onSaved={createWorkspace} />}</div></div>
}

render(<App />, document.getElementById('root'))

