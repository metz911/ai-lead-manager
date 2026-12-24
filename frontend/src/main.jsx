import { useState } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.jsx'
import Dashboard from './Dashboard.jsx'
import Drafts from './Drafts.jsx'

const pages = {
  Dashboard: <Dashboard />,
  'New enquiry': <App />,
  'Email drafts': <Drafts />,
}

function Root() {
  const [page, setPage] = useState('Dashboard')
  return (
    <>
      <nav>
        {Object.keys(pages).map((p) => <button key={p} onClick={() => setPage(p)}>{p}</button>)}
      </nav>
      {pages[page]}
    </>
  )
}

createRoot(document.getElementById('root')).render(<Root />)