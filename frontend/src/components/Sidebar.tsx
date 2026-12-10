interface SidebarProps {
  activePage: string
  onNavigate: (page: string) => void
}

function Sidebar({ activePage, onNavigate }: SidebarProps) {
  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="brand-icon">F</div>
        <span>FinSight</span>
      </div>

      <div className="nav-section">
        <p className="nav-label">WORKSPACE</p>

        <nav className="navigation">
          <button
            className={`nav-item ${activePage === 'dashboard' ? 'active' : ''}`}
            onClick={() => onNavigate('dashboard')}
          >
            <span>▦</span>Dashboard
          </button>

          <button
            className={`nav-item ${activePage === 'transactions' ? 'active' : ''}`}
            onClick={() => onNavigate('transactions')}
          >
            <span>⇄</span>Transactions
          </button>
          <button
  className={`nav-item ${activePage === 'upload' ? 'active' : ''}`}
  onClick={() => onNavigate('upload')}>
  <span>↑</span>Upload data
</button>

          <button className="nav-item" disabled>
            <span>▥</span>Analytics
          </button>
          <button
            className={`nav-item ${activePage === 'assistant' ? 'active' : ''}`}
            onClick={() => onNavigate('assistant')}>
            <span>✧</span>AI Assistant
          </button>
            <button
    className={`nav-item ${activePage === 'history' ? 'active' : ''}`}
    onClick={() => onNavigate('history')}>
    <span>◷</span>Investigation History
  </button>
        </nav>
      </div>

      <div className="sidebar-bottom">
        <div className="user-profile">
          <div className="avatar">U</div>
          <div>
            <strong>Your Account</strong>
            <span>Personal workspace</span>
          </div>
        </div>
      </div>
    </aside>

  )
}

export default Sidebar