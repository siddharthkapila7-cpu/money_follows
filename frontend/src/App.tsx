import { useState } from 'react'
import Sidebar from './components/Sidebar'
import Dashboard from './pages/Dashboard'
import Transactions from './pages/Transactions'
import Login from './pages/Login'
import { getToken } from './services/auth'
import './App.css'
import Upload from './pages/Upload'
import Assistant from './pages/Assistant'
import History from './pages/History'

function App() {
  const [isAuthenticated, setIsAuthenticated] = useState(
    () => Boolean(getToken())
  )

  const [activePage, setActivePage] = useState('dashboard')

  if (!isAuthenticated) {
    return (
      <Login onLoginSuccess={() => setIsAuthenticated(true)} />
    )
  }

  return (
    <div className="app-layout">
      <Sidebar
        activePage={activePage}
        onNavigate={setActivePage}
      />

      {activePage === 'dashboard' && <Dashboard />}
      {activePage === 'transactions' && <Transactions />}
      {activePage === 'upload' && <Upload />}
      {activePage === 'assistant' && <Assistant />}
      {activePage === 'history' && <History />}
    </div>
  )
}

export default App