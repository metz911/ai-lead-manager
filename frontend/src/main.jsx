import { useState } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.jsx'
import Dashboard from './Dashboard.jsx'

function Root() {
  const [page, setPage] = useState('dashboard')
  return (
    <>
      <nav>
        <button onClick={() => setPage('dashboard')}>Dashboard</button>
        <button onClick={() => setPage('form')}>New enquiry</button>
      </nav>
      {page === 'form' ? <App /> : <Dashboard />}
    </>
  )
}

createRoot(document.getElementById('root')).render(<Root />)