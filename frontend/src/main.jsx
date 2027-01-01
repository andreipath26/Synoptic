import { useEffect, useState } from 'preact/hooks'
import { render } from 'preact'
import './styles.css'

const demoItems = [
  { source: 'BriefingComputer', time: '12 min ago', title: 'Critical RCE flaw in popular file transfer tool exploited in the wild', text: 'Researchers report active exploitation of a newly disclosed remote code execution vulnerability.', tags: ['Vulnerability', 'Exploitation', 'File Transfer'], priority: 'Important', icon: '▣' },
  { source: 'The Record', time: '41 min ago', title: 'New malware campaign targets remote access infrastructure', text: 'A new campaign delivers a modular backdoor targeting remote access systems, with overlaps in tactics and tooling.', tags: ['Malware', 'Threat Actor', 'Remote Access'], priority: 'High', icon: '◈' },
  { source: 'CISA', time: '1 hr ago', title: 'Advisory updated for previously reported authentication bypass', text: 'Additional affected versions and mitigation guidance were added to the advisory.', tags: ['Advisory', 'Authentication', 'Mitigation'], priority: 'Normal', icon: '◇' },
  { source: 'GitHub Security', time: '2 hr ago', title: 'Maintainers publish a security release for a widely used package', text: 'The release includes a patch, migration notes, and a new disclosure timeline.', tags: ['Release', 'Open Source'], priority: 'Normal', icon: '⌘' },
]

const demoSources = [
  ['BriefingComputer', 'News', 'Healthy'], ['The Record', 'News', 'Healthy'], ['CISA', 'Official', 'Healthy'], ['GitHub Security', 'Repository', 'Healthy'], ['OISNTdefender', 'Social', 'Degraded']
]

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
  const rows = health.length ? health.map(source => [source.name, source.kind, source.consecutive_failures ? 'Degraded' : 'Healthy']) : (apiConnected ? [] : demoSources)
  const healthy = rows.filter(row => row[2] === 'Healthy').length
  return <section className="panel source-health">
    <header><h2>Source health</h2><button className="text-button" onClick={onViewSources}>View sources →</button></header>
    <div className="health-summary"><span className="health-ring">{rows.length ? Math.round((healthy / rows.length) * 100) : 0}%</span><div><b>{healthy} of {rows.length} sources healthy</b><small>{rows.length ? 'Based on the latest collection run' : 'No sources configured yet'}</small></div></div>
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

function Sidebar({ mode, setMode, onAddSource }) {
  const items = [['⌂', 'Overview'], ['⌁', 'Timeline'], ['▤', 'Sources'], ['♧', 'Entities'], ['▱', 'Saved views'], ['♧', 'Alerts'], ['⚙', 'Settings']]
  return <aside className="sidebar">
    <div className="brand"><span className="brand-mark">◇</span><b>Synoptic</b></div>
    <div className="workspace-select"><span className="workspace-mark">◇</span><div><b>Open Source Security</b><small>Workspace</small></div><span>⌄</span></div>
    <nav>{items.map(([icon, label]) => <button className={(label === 'Overview' && mode === 'world') || (label === 'Sources' && mode === 'sources') ? 'active' : ''} key={label} onClick={() => label === 'Overview' ? setMode('world') : label === 'Sources' ? setMode('sources') : null}><Icon>{icon}</Icon>{label}{label === 'Alerts' && <span className="nav-count">12</span>}</button>)}</nav>
    <div className="sidebar-section"><small>WORKSPACES</small><button><span className="workspace-bullet cyan" />Global Security</button><button><span className="workspace-bullet purple" />Tech & AI</button><button><span className="workspace-bullet amber" />Energy</button><button><span className="workspace-bullet green" />Supply Chain</button></div>
    <button className="add-source" onClick={onAddSource}><span>＋</span> Add source</button>
    <div className="sidebar-bottom"><span className="status-dot healthy" /><span>System operational</span><small>v0.1.0</small></div>
  </aside>
}

function VoiceCommand({ workspaceId }) {
  const [listening, setListening] = useState(false)
  const [transcript, setTranscript] = useState('')
  const [result, setResult] = useState('')
  const run = async (text) => { if (!workspaceId || !text.trim()) return; const response = await fetch(`/api/workspaces/${workspaceId}/commands`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ text }) }); const body = await response.json(); setResult(body.status === 'ok' ? `Executed: ${body.command}` : body.explanation || body.status) }
  const listen = () => { const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition; if (!SpeechRecognition) { setResult('Browser speech recognition is unavailable. Type the command in the search box.'); return } const recognition = new SpeechRecognition(); recognition.lang = navigator.language || 'en-US'; recognition.interimResults = true; recognition.onstart = () => { setListening(true); setResult('') }; recognition.onresult = event => { const text = Array.from(event.results).map(item => item[0].transcript).join(''); setTranscript(text); if (event.results[event.results.length - 1].isFinal) run(text) }; recognition.onerror = () => { setListening(false); setResult('Speech recognition failed; no audio was stored.') }; recognition.onend = () => setListening(false); recognition.start() }
  return <div className="voice-command"><button className={`voice-button ${listening ? 'listening' : ''}`} onClick={listen} aria-label="Speak a command">{listening ? '●' : '🎙'}</button>{transcript && <span className="voice-transcript" title={result}>{transcript}</span>}</div>
}

function Header({ mode, setMode, onUpdate, syncing, runtime, onAddSource, workspaceId }) {
  return <>
    <header className="topbar"><div className="search"><Icon>⌕</Icon><input placeholder="Search sources, topics, entities…" /><kbd>⌘ K</kbd><VoiceCommand workspaceId={workspaceId} /></div><div className="top-actions"><span className={`runtime-badge ${runtime.mode}`} title={runtime.reason}>{runtime.label}</span><span className="synced"><i /> Synced 2 min ago</span><button aria-label="Notifications">♧<span className="notification-dot" /></button><button className="avatar">AR</button><span>⌄</span></div></header>
    <div className="workspace-head"><div><div className="eyebrow">USER-DEFINED MONITORING WORKSPACE</div><h1>{mode === 'sources' ? 'Sources' : 'Open Source Security'}</h1><p>{mode === 'sources' ? 'Manage, test, and export the sources feeding this workspace.' : 'See what matters across your selected sources.'}</p></div><div className="workspace-actions">{mode === 'sources' && <button className="secondary" onClick={onAddSource}>＋ Add source</button>}<button className="primary" onClick={onUpdate}>{syncing ? '↻ Updating…' : '↻ Run update'}</button></div></div>
    <div className="mode-tabs" role="tablist">{[['command','Command Center','Maximum awareness'],['research','Research Desk','Evidence and analysis'],['world','World View','Flexible overview'],['sources','Sources','Ingestion and health']].map(([key, label, hint]) => <button key={key} className={mode === key ? 'active' : ''} onClick={() => setMode(key)} role="tab" aria-selected={mode === key}><b>{label}</b><small>{hint}</small></button>)}</div>
  </>
}

function SourcesView({ sources, workspaceId, onAddSource, onEdit, onDelete, onImport }) {
  return <main className="sources-layout"><section className="panel source-manager"><header><div><h2>Connected sources</h2><small>{sources.length} configured · free/public sources first</small></div><div className="source-manager-actions"><label className="secondary import-button">Import OPML<input type="file" accept=".opml,.xml,text/xml,application/xml" onChange={onImport} /></label><button className="secondary" onClick={() => window.open(`/api/workspaces/${workspaceId}/sources.opml`, '_blank')}>Export OPML</button><button className="primary" onClick={onAddSource}>＋ Add source</button></div></header>{sources.length === 0 && <div className="empty-state"><b>No sources yet</b><span>Add an RSS feed, webpage, or public source URL to begin collecting observations.</span><button className="primary" onClick={onAddSource}>Add your first source</button></div>}{sources.map(source => <div className="managed-source" key={source.id}><span className={`status-dot ${source.consecutive_failures ? 'degraded' : 'healthy'}`} /><div className="managed-source-main"><b>{source.name}</b><small>{source.kind.toUpperCase()} · {source.url}</small></div><div className="managed-source-meta"><span>{source.last_success_at ? 'Healthy' : source.last_error ? 'Needs attention' : 'Not checked'}</span><small>{source.consecutive_failures ? `${source.consecutive_failures} failures` : 'Ready'}</small></div><div className="managed-source-actions"><button className="text-button" onClick={() => onEdit(source)}>Edit</button><button className="text-button danger" onClick={() => onDelete(source)}>Delete</button></div></div>)}</section></main>
}

function AddSourceDialog({ workspaceId, existing, onClose, onSaved }) {
  const [name, setName] = useState(existing?.name || '')
  const [url, setUrl] = useState(existing?.url || '')
  const [kind, setKind] = useState(existing?.kind || 'rss')
  const [error, setError] = useState('')
  const [discovering, setDiscovering] = useState(false)
  const [suggestions, setSuggestions] = useState([])
  const save = async (event) => { event.preventDefault(); setError(''); try { const path = existing ? `/api/workspaces/${workspaceId}/sources/${existing.id}` : `/api/workspaces/${workspaceId}/sources`; const response = await fetch(path, { method: existing ? 'PATCH' : 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ name, url, kind }) }); if (!response.ok) { const body = await response.json().catch(() => ({})); throw new Error(body.detail || 'Could not save source') } onSaved() } catch (err) { setError(err.message) } }
  const discover = async () => { setError(''); setDiscovering(true); try { const response = await fetch(`/api/discover?url=${encodeURIComponent(url)}`); const body = await response.json(); if (!response.ok) throw new Error(body.detail || 'Discovery failed'); setSuggestions(body.feeds || []) } catch (err) { setError(err.message) } finally { setDiscovering(false) } }
  return <div className="dialog-backdrop" role="presentation"><form className="source-dialog panel" onSubmit={save}><header><h2>{existing ? 'Edit source' : 'Add source'}</h2><button type="button" className="text-button" onClick={onClose}>Close</button></header><label>Name<input value={name} onInput={e => setName(e.currentTarget.value)} placeholder="Example: BBC World" required /></label><label>Public URL<div className="discover-row"><input type="url" value={url} onInput={e => setUrl(e.currentTarget.value)} placeholder="https://example.org" required /><button type="button" className="secondary" onClick={discover} disabled={discovering}>{discovering ? '…' : 'Discover'}</button></div></label>{suggestions.length > 0 && <div className="suggestions"><small>Discovered feeds</small>{suggestions.map(feed => <button type="button" key={feed.url} onClick={() => { setUrl(feed.url); setKind('rss') }}>{feed.url}</button>)}</div>}<label>Source type<select value={kind} onChange={e => setKind(e.currentTarget.value)}><option value="rss">RSS / Atom feed</option><option value="webpage">Webpage</option></select></label>{error && <div className="form-error">{error}</div>}<footer><button type="button" className="secondary" onClick={onClose}>Cancel</button><button className="primary">{existing ? 'Save changes' : 'Add source'}</button></footer></form></div>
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

function ResearchDesk({ items }) {
  return <main className="research-layout"><aside className="research-tree panel"><header><h2>Projects</h2><button>＋</button></header>{['Open Source Security','Key questions','Claims','Evidence','Timeline','Notes','Drafts','Exports'].map((x,i) => <button className={i === 1 ? 'selected' : ''} key={x}>{i === 0 ? '▾ ' : '◻ '}{x}</button>)}<button className="new-project">＋ New project</button></aside><section className="research-main"><div className="crumbs">Open Source Security <span>›</span> Key questions</div><div className="research-title"><div><span className="pill">Research</span><h2>What changed across the tracked security landscape?</h2><small>Updated 14:37 UTC · 24 sources · 7 collaborators</small></div><button className="secondary">☆</button></div><div className="research-tabs"><button className="active">Analysis</button><button>Evidence (24)</button><button>Citations (24)</button><button>Timeline</button><button>Notes (7)</button></div><section className="answer-card panel"><div className="answer-label">WORKING ANSWER</div><p>Recent activity is concentrated around vulnerability disclosures and changes to remote-access tooling. The strongest signal is supported by multiple independent technical sources, while two claims remain unconfirmed.</p><div className="citation-row"><span>▤ Supported by 12 sources</span><span>◌ 2 unresolved claims</span><button className="text-button">Inspect evidence →</button></div></section><section className="panel evidence-panel"><header><h2>Evidence</h2><button className="text-button">+ Add evidence</button></header>{items.slice(0,3).map((item,i) => <div className="evidence-row" key={i}><div className="evidence-icon">{item.icon}</div><div><b>{item.title}</b><small>{item.source} · {item.time}</small></div><span className="tag">{item.tags[0]}</span></div>)}</section></section><aside className="source-inspector panel"><header><h2>Source inspector</h2><button>•••</button></header><div className="inspector-image">◇</div><h3>Evidence provenance</h3><div className="provenance"><p><span className="status-dot healthy" />Source verified</p><p><span className="status-dot healthy" />First seen: 13:52 UTC</p><p><span className="status-dot degraded" />Updated: 14:35 UTC</p></div><h3>Reliability</h3><div className="reliability"><b>High</b><span>Independent technical source</span></div><button className="primary full">Open full source ↗</button></aside></main>
}

function App() {
  const [mode, setMode] = useState('world')
  const [items, setItems] = useState(demoItems)
  const [health, setHealth] = useState([])
  const [sources, setSources] = useState([])
  const [workspaceId, setWorkspaceId] = useState(null)
  const [apiConnected, setApiConnected] = useState(false)
  const [syncing, setSyncing] = useState(false)
  const [runtime, setRuntime] = useState({ mode: 'adaptive', label: 'Adaptive', reason: 'Assessing this device and connection' })
  const [showAddSource, setShowAddSource] = useState(false)
  const [editingSource, setEditingSource] = useState(null)
  const applyApiData = (itemData, sourceData = sources) => setItems(itemData.map(item => ({ ...item, source: sourceData.find(source => source.id === item.source_id)?.name || `Source ${item.source_id}`, time: item.published_at || item.collected_at, tags: item.matched_topics, priority: 'Normal', icon: '◇' })))
  const loadWorkspace = async (id) => { const [itemResponse, healthResponse, sourceResponse] = await Promise.all([fetch(`/api/workspaces/${id}/items`), fetch(`/api/workspaces/${id}/sources/health`), fetch(`/api/workspaces/${id}/sources`)]); const loadedSources = sourceResponse.ok ? await sourceResponse.json() : []; if (sourceResponse.ok) setSources(loadedSources); if (itemResponse.ok) applyApiData(await itemResponse.json(), loadedSources); if (healthResponse.ok) setHealth(await healthResponse.json()) }
  const update = async () => { setSyncing(true); try { if (workspaceId) { await fetch(`/api/workspaces/${workspaceId}/ingest`, { method: 'POST' }); await loadWorkspace(workspaceId) } else { const response = await fetch('/api/workspaces/1/items'); if (response.ok) applyApiData(await response.json()) } } catch { /* Demo data keeps the dashboard usable without the API. */ } finally { setTimeout(() => setSyncing(false), 500) } }
  const deleteSource = async (source) => { if (!window.confirm(`Delete ${source.name}? Collected items from this source will also be removed.`)) return; await fetch(`/api/workspaces/${workspaceId}/sources/${source.id}`, { method: 'DELETE' }); await loadWorkspace(workspaceId) }
  const importOpml = async (event) => { const file = event.currentTarget.files?.[0]; if (!file || !workspaceId) return; const response = await fetch(`/api/workspaces/${workspaceId}/sources/import-opml`, { method: 'POST', body: (() => { const data = new FormData(); data.append('file', file); return data })() }); if (response.ok) await loadWorkspace(workspaceId); event.currentTarget.value = '' }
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
  useEffect(() => { (async () => { try { const response = await fetch('/api/workspaces'); if (!response.ok) return; const workspaces = await response.json(); if (workspaces.length) { setApiConnected(true); setWorkspaceId(workspaces[0].id); await loadWorkspace(workspaces[0].id) } } catch { setApiConnected(false) } })() }, [])
  return <div className={`app-shell runtime-${runtime.mode}`}><Sidebar mode={mode} setMode={setMode} onAddSource={() => setShowAddSource(true)} /><div className="main-shell"><Header mode={mode} setMode={setMode} onUpdate={update} syncing={syncing} onAddSource={() => setShowAddSource(true)} workspaceId={workspaceId} runtime={{ ...runtime, reason: apiConnected ? 'Connected to Synoptic API' : runtime.reason }} />{runtime.mode !== 'full' && runtime.mode !== 'adaptive' && <div className="runtime-banner">{runtime.mode === 'offline' ? 'Offline mode: showing cached material and queuing updates.' : 'Adaptive mode: reducing media, animation, and refresh traffic for this device or connection.'}</div>}{mode === 'world' && <WorldView items={items} health={health} apiConnected={apiConnected} onViewSources={() => setMode('sources')} />}{mode === 'command' && <CommandCenter items={items} health={health} apiConnected={apiConnected} onViewSources={() => setMode('sources')} />}{mode === 'research' && <ResearchDesk items={items} />}{mode === 'sources' && <SourcesView sources={sources} workspaceId={workspaceId} onAddSource={() => setShowAddSource(true)} onEdit={source => setEditingSource(source)} onDelete={deleteSource} onImport={importOpml} />}{(showAddSource || editingSource) && workspaceId && <AddSourceDialog workspaceId={workspaceId} existing={editingSource} onClose={() => { setShowAddSource(false); setEditingSource(null) }} onSaved={() => { setShowAddSource(false); setEditingSource(null); loadWorkspace(workspaceId); setMode('sources') }} />}</div></div>
}

render(<App />, document.getElementById('root'))
