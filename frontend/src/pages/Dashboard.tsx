
import { useEffect, useState } from 'react'
import { getMonthlyAnalytics } from '../services/analyticsApi'
import type { MonthlySpending } from '../types/analytics'

function Dashboard() {
  const [months, setMonths] = useState<MonthlySpending[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    async function loadAnalytics() {
      try {
        const data = await getMonthlyAnalytics()
        setMonths(data.months)
      } catch (err) {
        setError(
          err instanceof Error
            ? err.message
            : 'Unable to load financial data.'
        )
      } finally {
        setLoading(false)
      }
    }

    loadAnalytics()
  }, [])

  const latestMonth = months[months.length - 1]

  function formatCurrency(amount: string, currency: string) {
    return new Intl.NumberFormat('en-IN', {
      style: 'currency',
      currency,
      maximumFractionDigits: 2,
    }).format(Number(amount))
  }

  function formatMonth(month: string) {
    return new Date(`${month}T00:00:00`).toLocaleDateString('en-IN', {
      month: 'long',
      year: 'numeric',
    })
  }

  const maxSpending = Math.max(
    ...months.map((item) => Number(item.total_spent)),
    1
  )

  return (
    <main className="main-content">
      <header className="topbar">
        <div>
          <p className="breadcrumb">WORKSPACE / OVERVIEW</p>
          <h1>Dashboard</h1>
        </div>

        <div className="topbar-right">
          <span className="date-label">
            {latestMonth ? formatMonth(latestMonth.month) : 'Monthly overview'}
          </span>
          <div className="avatar">U</div>
        </div>
      </header>

      <section className="welcome-section">
        <div>
          <h2>Your financial overview</h2>
          <p>Understand your spending. Make smarter decisions.</p>
        </div>
        <span className="period-badge">Monthly overview</span>
      </section>

      {loading && (
        <p className="dashboard-message">Loading your financial data...</p>
      )}

      {error && (
        <p className="dashboard-error">
          Unable to load analytics: {error}
        </p>
      )}

      {!loading && !error && (
        <>
          {latestMonth ? (
            <>
              <section className="stats-grid">
                <article className="stat-card">
                  <p>Total expenses</p>
                  <h3>
                    {formatCurrency(
                      latestMonth.total_spent,
                      latestMonth.currency
                    )}
                  </h3>
                  <span className="stat-change neutral">
                    {formatMonth(latestMonth.month)}
                  </span>
                </article>

                <article className="stat-card">
                  <p>Transactions</p>
                  <h3>{latestMonth.transaction_count}</h3>
                  <span className="stat-change neutral">
                    This month
                  </span>
                </article>
              </section>

              <section className="dashboard-grid">
                <article className="panel spending-panel">
                  <div className="panel-heading">
                    <div>
                      <h3>Spending overview</h3>
                      <p>Your monthly spending trend</p>
                    </div>
                    <span className="panel-period">
                      {months.length} month(s)
                    </span>
                  </div>

                  <div className="chart">
                    {months.map((item) => {
                      const height =
                        (Number(item.total_spent) / maxSpending) * 100

                      return (
                        <div className="chart-column" key={item.month}>
                          <div className="bar-track">
                            <div
                              className="bar"
                              style={{ height: `${height}%` }}
                            />
                          </div>
                          <span>
                            {new Date(
                              `${item.month}T00:00:00`
                            ).toLocaleDateString('en-IN', {
                              month: 'short',
                            })}
                          </span>
                        </div>
                      )
                    })}
                  </div>
                </article>
              </section>
            </>
          ) : (
            <p className="dashboard-message">
              No financial data is available yet. Upload some transactions
              to get started.
            </p>
          )}
        </>
      )}
    </main>
  )
}

export default Dashboard
