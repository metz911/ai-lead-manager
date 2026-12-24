import Stats from './Stats.jsx'
import { useEffect, useState } from 'react'

export default function Dashboard() {
  const [leads, setLeads] = useState([])
  const [search, setSearch] = useState('')
  const [filter, setFilter] = useState('all')
  const [note, setNote] = useState('Loading...')

  useEffect(() => {
    fetch('/api/leads')
      .then((res) => (res.ok ? res.json() : Promise.reject()))
      .then((data) => { setLeads(data); setNote('') })
      .catch(() => setNote('Could not load leads. Is the backend running?'))
  }, [])

  async function changeStatus(id, status) {
    try {
      const res = await fetch(`/api/leads/${id}`, {
        method: 'PATCH',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ status }),
      })
      if (!res.ok) throw new Error()
      setLeads((old) => old.map((l) => (l.id === id ? { ...l, status } : l)))
      setNote('')
    } catch {
      setNote('Could not update the status. Please try again.')
    }
  }

  const shown = leads.filter((l) =>
    (filter === 'all' || l.category === filter) &&
    `${l.name} ${l.email} ${l.company} ${l.service}`
      .toLowerCase().includes(search.toLowerCase()))

  return (
    <main className="wide">
      <small>Demonstration project: fictional data, analysis source shown per lead</small>
      <h1>Lead Dashboard</h1>
      <Stats leads={leads} />
      <div className="cards">
        {['all', 'hot', 'warm', 'cold'].map((c) => (
          <button key={c} aria-pressed={filter === c} onClick={() => setFilter(c)}>
            {c.toUpperCase()}: {leads.filter((l) => c === 'all' || l.category === c).length}
          </button>
        ))}
      </div>
      <input placeholder="Search name, email, company or service"
        value={search} onChange={(e) => setSearch(e.target.value)} />
      <p role="status">{note || `${shown.length} leads shown`}</p>
      <div className="scroll">
        <table>
          <thead>
            <tr><th>Name</th><th>Service</th><th>Budget</th><th>Category</th><th>Reason</th><th>Status</th></tr>
          </thead>
          <tbody>
            {shown.map((l) => (
              <tr key={l.id}>
                <td>{l.name}<br /><small>{l.email}</small></td>
                <td>{l.service}</td>
                <td>€{l.budget.toLocaleString('en-US')}</td>
                <td className={l.category}>{l.category}</td>
                <td>{l.summary}<br />{l.reasoning}<br /><small>{l.source}</small></td>
                <td>
                  <select value={l.status} onChange={(e) => changeStatus(l.id, e.target.value)}>
                    <option value="new">New</option>
                    <option value="contacted">Contacted</option>
                    <option value="closed">Closed</option>
                  </select>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </main>
  )
}