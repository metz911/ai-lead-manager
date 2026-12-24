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

  const shown = leads.filter((l) =>
    (filter === 'all' || l.category === filter) &&
    `${l.name} ${l.email} ${l.company} ${l.service}`
      .toLowerCase().includes(search.toLowerCase()))

  return (
    <main className="wide">
      <small>Demonstration project: fictional data, rule-based analysis</small>
      <h1>Lead Dashboard</h1>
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
            <tr><th>Name</th><th>Service</th><th>Budget</th><th>Category</th><th>Reason</th></tr>
          </thead>
          <tbody>
            {shown.map((l) => (
              <tr key={l.id}>
                <td>{l.name}<br /><small>{l.email}</small></td>
                <td>{l.service}</td>
                <td>€{l.budget.toLocaleString('en-US')}</td>
                <td className={l.category}>{l.category}</td>
                <td>{l.reasoning}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </main>
  )
}