import { useEffect, useState } from 'react'
import { getTransactions } from '../services/transactionsApi'
import type { Transaction } from '../types/transactions'

function Transactions() {
  const [transactions, setTransactions] = useState<Transaction[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    async function loadTransactions() {
      try {
        const data = await getTransactions()
        setTransactions(data.transactions)
      } catch (err) {
        setError(
          err instanceof Error
            ? err.message
            : 'Unable to load transactions.'
        )
      } finally {
        setLoading(false)
      }
    }

    loadTransactions()
  }, [])

  function formatCurrency(amount: string, currency: string) {
    return new Intl.NumberFormat('en-IN', {
      style: 'currency',
      currency,
      maximumFractionDigits: 2,
    }).format(Number(amount))
  }

  return (
    <main className="main-content">
      <header className="topbar">
        <div>
          <p className="breadcrumb">WORKSPACE / ACTIVITY</p>
          <h1>Transactions</h1>
        </div>
      </header>

      <section className="welcome-section">
        <div>
          <h2>Transaction history</h2>
          <p>Review your income and expenses.</p>
        </div>
      </section>

      {loading && (
        <p className="dashboard-message">
          Loading transactions...
        </p>
      )}

      {error && (
        <p className="dashboard-error">
          Unable to load transactions: {error}
        </p>
      )}

      {!loading && !error && (
        <section className="panel">
          <div className="panel-heading">
            <div>
              <h3>All transactions</h3>
              <p>{transactions.length} transactions displayed</p>
            </div>
          </div>

          {transactions.length === 0 ? (
            <p className="dashboard-message">
              No transactions found.
            </p>
          ) : (
            <div className="transaction-list">
              {transactions.map((transaction) => (
                <article
                  className="transaction-row"
                  key={transaction.id}
                >
                  <div className="transaction-info">
                    <strong>
                      {transaction.merchant || 'Unknown merchant'}
                    </strong>
                    <span>
                      {transaction.category || 'Uncategorized'}
                      {' · '}
                      {transaction.transaction_date}
                    </span>
                  </div>

                  <div
                    className={
                      transaction.transaction_type === 'income'
                        ? 'transaction-amount income'
                        : 'transaction-amount expense'
                    }
                  >
                    {transaction.transaction_type === 'income'
                      ? '+'
                      : '-'}
                    {formatCurrency(
                      transaction.amount,
                      transaction.currency
                    )}
                  </div>
                </article>
              ))}
            </div>
          )}
        </section>
      )}
    </main>
  )
}

export default Transactions