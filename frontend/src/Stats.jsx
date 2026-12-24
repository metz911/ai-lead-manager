export default function Stats({ leads }) {
  const open = leads.filter((l) => l.status !== 'closed')
  const total = open.reduce((sum, l) => sum + l.budget, 0)
  const average = leads.length
    ? leads.reduce((sum, l) => sum + l.budget, 0) / leads.length
    : 0
  const euro = (n) => '€' + Math.round(n).toLocaleString('en-US')

  return (
    <section style={{ marginBottom: 20 }}>
      <p>
        <strong>Stated budgets, open leads:</strong> {euro(total)}
        {' | '}
        <strong>Average budget, all leads:</strong> {euro(average)}
      </p>
      {['new', 'contacted', 'closed'].map((status) => {
        const count = leads.filter((l) => l.status === status).length
        return (
          <label key={status}>
            {status.toUpperCase()}: {count}
            <progress value={count} max={leads.length || 1} style={{ width: '100%' }} />
          </label>
        )
      })}
    </section>
  )
}