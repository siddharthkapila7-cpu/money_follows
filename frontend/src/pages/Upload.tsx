import { useState } from 'react'
import { uploadTransactions } from '../services/uploadApi'

function Upload() {
  const [file, setFile] = useState<File | null>(null)
  const [loading, setLoading] = useState(false)
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')

  async function handleUpload() {
    if (!file) {
      setError('Please select a CSV file first.')
      return
    }

    setLoading(true)
    setMessage('')
    setError('')

    try {
      const result = await uploadTransactions(file)

      setMessage(
        `${result.imported_count} transactions imported successfully.`
      )
      setFile(null)
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : 'Unable to upload the file.'
      )
    } finally {
      setLoading(false)
    }
  }

  return (
    <main className="main-content">
      <header className="topbar">
        <div>
          <p className="breadcrumb">WORKSPACE / IMPORT</p>
          <h1>Upload transactions</h1>
        </div>
      </header>

      <section className="welcome-section">
        <div>
          <h2>Import your financial data</h2>
          <p>Upload a CSV file to add transactions to your account.</p>
        </div>
      </section>

      <section className="panel upload-panel">
        <h3>Select a CSV file</h3>
        <p className="upload-description">
          Choose a CSV file containing your transaction records.
        </p>

        <input
          type="file"
          accept=".csv,text/csv"
          onChange={(event) => {
            setFile(event.target.files?.[0] ?? null)
            setMessage('')
            setError('')
          }}
        />

        {file && (
          <p className="selected-file">
            Selected: {file.name}
          </p>
        )}

        <button
          className="upload-button"
          onClick={handleUpload}
          disabled={loading || !file}
        >
          {loading ? 'Uploading...' : 'Upload transactions'}
        </button>

        {message && (
          <p className="upload-success">{message}</p>
        )}

        {error && (
          <p className="dashboard-error">{error}</p>
        )}
      </section>
    </main>
  )
}

export default Upload