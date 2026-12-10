import ReactMarkdown from 'react-markdown'
import { useEffect, useState } from 'react'
import {
  getInvestigationHistory,
  getInvestigationDetail,
} from '../services/investigationHistoryApi'
import type {
  InvestigationHistoryItem,
  InvestigationDetail,
} from '../types/investigationHistory'

function History() {
  const [investigations, setInvestigations] = useState<InvestigationHistoryItem[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [selectedInvestigation, setSelectedInvestigation] =
    useState<InvestigationDetail | null>(null)
  const [detailLoading, setDetailLoading] = useState(false)

  useEffect(() => {
    async function loadHistory() {
      try {
        const data = await getInvestigationHistory()
        setInvestigations(data)
      } catch (err) {
        setError(
          err instanceof Error
            ? err.message
            : 'Unable to load investigation history.'
        )
      } finally {
        setLoading(false)
      }
    }

    loadHistory()
  }, [])

  function formatDate(date: string) {
    return new Date(date).toLocaleString('en-IN', {
      dateStyle: 'medium',
      timeStyle: 'short',
    })
  }

  async function handleSelectInvestigation(id: string) {
    setDetailLoading(true)
    setError('')
    setSelectedInvestigation(null)

    try {
      const detail = await getInvestigationDetail(id)
      setSelectedInvestigation(detail)
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : 'Unable to load investigation details.'
      )
    } finally {
      setDetailLoading(false)
    }
  }

  return (
    <main className="main-content">
      <header className="topbar">
        <div>
          <p className="breadcrumb">WORKSPACE / RECORDS</p>
          <h1>Investigation History</h1>
        </div>
      </header>

      <section className="welcome-section">
        <div>
          <h2>Previous investigations</h2>
          <p>Review questions you've previously asked your AI assistant.</p>
        </div>
      </section>

      {loading && (
        <p className="dashboard-message">Loading investigation history...</p>
      )}

      {error && (
        <p className="dashboard-error">{error}</p>
      )}

      {!loading && !error && (
        <section className="panel">
          <div className="panel-heading">
            <div>
              <h3>Your investigations</h3>
              <p>{investigations.length} investigations found</p>
            </div>
          </div>

          {investigations.length === 0 ? (
            <p className="dashboard-message">
              You haven't performed any investigations yet.
            </p>
          ) : (
            <div className="transaction-list">
              {investigations.map((item) => (
                <button
  className="history-item"
  key={item.id}
  onClick={() => handleSelectInvestigation(item.id)}
>
                  <div className="transaction-info">
                    <strong>{item.question}</strong>
                    <span>
                      Month: {item.current_month}
                      {' · '}
                      {formatDate(item.created_at)}
                    </span>
                  </div>
                </button>
              ))}
            </div>
          )}
        </section>
      )}
            {detailLoading && (
        <p className="dashboard-message">
          Loading investigation details...
        </p>
      )}

      {selectedInvestigation && (
        <section className="panel investigation-detail">
          <div className="panel-heading">
            <div>
              <h3>Investigation conversation</h3>
              <p>
                Month: {selectedInvestigation.current_month}
                {' · '}
                {formatDate(selectedInvestigation.created_at)}
              </p>
            </div>
          </div>

          <div className="chat-messages">
            {selectedInvestigation.messages.map((message) => (
              <article
                className={`chat-message ${message.role}`}
                key={message.id}
              >
                <div className="message-label">
                  {message.role === 'user' ? 'You' : 'FinSight AI'}
                </div>

                {message.role === 'user' ? (
                  <p>{message.content}</p>
                ) : (
                  <div className="markdown-answer">
                    <ReactMarkdown>{message.content}</ReactMarkdown>
                  </div>
                )}
              </article>
            ))}
          </div>
        </section>
      )}
    </main>
  )
}

export default History
