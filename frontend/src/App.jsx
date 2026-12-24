import { useState } from 'react'

const fields = [
  { name: 'name', label: 'Name', required: true, minLength: 2, maxLength: 100 },
  { name: 'email', label: 'Email', type: 'email', required: true },
  { name: 'company', label: 'Company', maxLength: 100 },
  { name: 'service', label: 'Service needed', required: true, minLength: 2, maxLength: 100 },
  { name: 'budget', label: 'Budget (€)', type: 'number', required: true, min: 0, step: 'any' },
]

export default function App() {
  const [status, setStatus] = useState('')
  const [sending, setSending] = useState(false)

  async function handleSubmit(event) {
    event.preventDefault()
    const form = event.target
    const data = Object.fromEntries(new FormData(form))
    data.budget = Number(data.budget)
    setSending(true)
    setStatus('')
    try {
      const res = await fetch('/api/leads', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data),
      })
      if (res.status === 422) throw new Error('Please check your details.')
      if (res.status === 409) throw new Error('We already received this enquiry.')
      if (!res.ok) throw new Error('Server error. Is the backend running?')
      form.reset()
      setStatus('Thank you! Your enquiry was saved.')
    } catch (error) {
      setStatus(error.message)
    } finally {
      setSending(false)
    }
  }

  return (
    <main>
      <small>Demonstration project: use fictional data only</small>
      <h1>Customer Enquiry</h1>
      <form onSubmit={handleSubmit}>
        {fields.map(({ label, ...props }) => (
          <label key={props.name}>{label}<input {...props} /></label>
        ))}
        <label>Message
          <textarea name="message" rows="4" required minLength={10} maxLength={2000} />
        </label>
        <button disabled={sending}>{sending ? 'Saving...' : 'Send enquiry'}</button>
      </form>
      <p role="status">{status}</p>
    </main>
  )
}