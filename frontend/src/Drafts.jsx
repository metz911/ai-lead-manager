import { useEffect, useState } from 'react'

export default function Drafts() {
  const [leads, setLeads] = useState([])
  const [id, setId] = useState('')
  const [draft, setDraft] = useState(null)
  const [note, setNote] = useState('')

  async function call(url, options) {
    const res = await fetch(url, options)
    if (!res.ok) throw new Error()
    return res.json()
  }

  useEffect(() => {
    call('/api/leads').then(setLeads).catch(() => setNote('Could not load leads.'))
  }, [])

  async function open(leadId) {
    setId(leadId)
    setDraft(null)
    setNote('')
    if (!leadId) return
    try {
      setDraft(await call(`/api/leads/${leadId}/draft`, { method: 'POST' }))
    } catch {
      setNote('Could not open the draft.')
    }
  }

  async function save(approved) {
    try {
      setDraft(await call(`/api/leads/${id}/draft`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ ...draft, approved }),
      }))
      setNote(approved ? 'Approved. Demo mode: no email was sent.' : 'Draft saved.')
    } catch {
      setNote('Could not save. Check the subject and message.')
    }
  }

  const edit = (change) => { setDraft({ ...draft, ...change, approved: false }); setNote('') }

  return (
    <main className="wide">
      <small>Demonstration project: template drafts, nothing is sent</small>
      <h1>Email Drafts</h1>
      <label>Customer
        <select value={id} onChange={(e) => open(e.target.value)}>
          <option value="">Choose a customer</option>
          {leads.map((l) => <option key={l.id} value={l.id}>{l.name}</option>)}
        </select>
      </label>
      {draft && (
        <form onSubmit={(e) => e.preventDefault()}>
          <p>{draft.approved ? 'Approved' : 'Not approved'}</p>
          <label>Subject<input value={draft.subject} onChange={(e) => edit({ subject: e.target.value })} /></label>
          <label>Message<textarea rows="9" value={draft.body} onChange={(e) => edit({ body: e.target.value })} /></label>
          <button type="button" onClick={() => save(false)}>Save draft</button>
          <button type="button" onClick={() => save(true)}>Approve</button>
        </form>
      )}
      <p role="status">{note}</p>
    </main>
  )
}