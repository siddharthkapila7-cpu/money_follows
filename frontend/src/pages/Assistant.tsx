
import { useState } from 'react'
import ReactMarkdown from 'react-markdown'
import { investigateSpending } from '../services/investigationApi'
import type { InvestigationResponse } from '../types/investigation'

interface ChatMessage {
  id: number
  role: 'user' | 'assistant'
  content: string
  currentMonth?: string
}

function Assistant() {
  const [question, setQuestion] = useState('')
  const [messages, setMessages] = useState<ChatMessage[]>([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  async function handleSubmit() {
    const trimmedQuestion = question.trim()

    if (!trimmedQuestion || loading) {
      return
    }

    const userMessage: ChatMessage = {
      id: Date.now(),
      role: 'user',
      content: trimmedQuestion,
    }

    setMessages((previous) => [...previous, userMessage])
    setQuestion('')
    setError('')
    setLoading(true)

    try {
      const result: InvestigationResponse =
        await investigateSpending(trimmedQuestion)

      const assistantMessage: ChatMessage = {
        id: Date.now() + 1,
        role: 'assistant',
        content: result.answer,
        currentMonth: result.current_month,
      }

      setMessages((previous) => [...previous, assistantMessage])
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : 'Unable to complete the investigation.'
      )
    } finally {
      setLoading(false)
    }
  }

  return (
    <main className="main-content">
      <header className="topbar">
        <div>
          <p className="breadcrumb">WORKSPACE / INTELLIGENCE</p>
          <h1>AI Financial Assistant</h1>
        </div>
      </header>

      <section className="welcome-section">
        <div>
          <h2>Investigate your spending</h2>
          <p>
            Ask questions about your financial activity and get
            evidence-based explanations.
          </p>
        </div>
      </section>

      <section className="panel assistant-panel">
        <div className="panel-heading">
          <div>
            <h3>Financial investigation</h3>
            <p>Powered by your transaction data</p>
          </div>
        </div>

        <div className="chat-messages">
          {messages.length === 0 && (
            <div className="chat-empty">
              <h3>What would you like to investigate?</h3>
              <p>
                Ask why your spending changed, which categories
                increased, or where you could save money.
              </p>
            </div>
          )}

          {messages.map((message) => (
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
                <>
                  {message.currentMonth && (
                    <p className="investigation-period">
                      Investigation month: {message.currentMonth}
                    </p>
                  )}

                  <div className="markdown-answer">
                    <ReactMarkdown>
                      {message.content}
                    </ReactMarkdown>
                  </div>
                </>
              )}
            </article>
          ))}

          {loading && (
            <div className="chat-loading">
              Investigating your financial data...
            </div>
          )}
        </div>

        {error && (
          <p className="dashboard-error">{error}</p>
        )}

        <div className="chat-input-area">
          <textarea
            value={question}
            onChange={(event) => setQuestion(event.target.value)}
            placeholder="Ask a question about your spending..."
            rows={3}
            disabled={loading}
          />

          <button
            className="upload-button"
            onClick={handleSubmit}
            disabled={loading || !question.trim()}
          >
            {loading ? 'Investigating...' : 'Investigate'}
          </button>
        </div>
      </section>
    </main>
  )
}

export default Assistant
