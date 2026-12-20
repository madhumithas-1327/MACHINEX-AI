import { useState, useEffect } from 'react'
import './App.css'

const API = import.meta.env.VITE_AI_API_URL || 'http://127.0.0.1:8000'
const BACKEND = import.meta.env.VITE_BACKEND_URL || 'http://localhost:8080'

function App() {
  const [question, setQuestion] = useState('')
  const [answer, setAnswer] = useState(null)
  const [loading, setLoading] = useState(false)
  const [uploading, setUploading] = useState(false)
  const [file, setFile] = useState(null)
  const [message, setMessage] = useState('')
  const [active, setActive] = useState('Dashboard')

  const [equipmentList, setEquipmentList] = useState([])
  const [selectedEquipment, setSelectedEquipment] = useState('')
  const [equipmentLoading, setEquipmentLoading] = useState(true)

  // Load equipment from Spring Boot
  useEffect(() => {
    async function loadEquipment() {
      try {
        const response = await fetch(`${BACKEND}/api/equipment`)

        if (!response.ok) {
          throw new Error('Could not load equipment')
        }

        const data = await response.json()

        setEquipmentList(data)

        if (data.length > 0) {
          setSelectedEquipment(String(data[0].id))
        }
      } catch (error) {
        setMessage(`Equipment loading error: ${error.message}`)
      } finally {
        setEquipmentLoading(false)
      }
    }

    loadEquipment()
  }, [])

  // AI troubleshooting
  async function askAI(e) {
    e.preventDefault()

    if (!question.trim()) {
      setMessage('Please enter a troubleshooting question.')
      return
    }

    if (!selectedEquipment) {
      setMessage('Please select an equipment record first.')
      return
    }

    setLoading(true)
    setAnswer(null)
    setMessage('')

    try {
      const response = await fetch(
        `${BACKEND}/api/ai/ask/${selectedEquipment}`,
        {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json'
          },
          body: JSON.stringify({ question })
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || data.error || 'AI request failed')
      }

      setAnswer(data)

    } catch (error) {
      setMessage(`AI connection error: ${error.message}`)
    } finally {
      setLoading(false)
    }
  }

  // Upload PDF with selected equipment metadata
  async function uploadManual(e) {
    e.preventDefault()

    if (!file) {
      setMessage('Please select a PDF manual.')
      return
    }

    if (!currentEquipment) {
      setMessage('Please select equipment before uploading.')
      return
    }

    setUploading(true)
    setMessage('')

    try {
      const formData = new FormData()

      formData.append('file', file)
      formData.append(
        'equipment_name',
        currentEquipment.equipmentName || ''
      )
      formData.append(
        'manufacturer',
        currentEquipment.manufacturer || ''
      )
      formData.append(
        'model_number',
        currentEquipment.modelNumber || ''
      )

      const response = await fetch(
        `${API}/api/ingestion/upload`,
        {
          method: 'POST',
          body: formData
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Upload failed')
      }

      setMessage(
        `Manual indexed successfully for ${currentEquipment.equipmentName} (${currentEquipment.modelNumber}): ${data.data.total_chunks} chunks created.`
      )

      setFile(null)
      e.target.reset()

    } catch (error) {
      setMessage(`Upload error: ${error.message}`)
    } finally {
      setUploading(false)
    }
  }

  const navigation = [
    'Dashboard',
    'AI Troubleshooting',
    'Manual Library'
  ]

  const currentEquipment = equipmentList.find(
    item => String(item.id) === selectedEquipment
  )

  return (
    <div className="app-shell">

      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">M</div>
          <div>
            <h2>MACHINEX<span>-AI</span></h2>
            <small>FIELD REPAIR INTELLIGENCE</small>
          </div>
        </div>

        <p className="nav-label">WORKSPACE</p>

        <nav>
          {navigation.map(item => (
            <button
              key={item}
              className={
                active === item ? 'nav-item active' : 'nav-item'
              }
              onClick={() => setActive(item)}
            >
              <span>
                {{
                  Dashboard: '▦',
                  'AI Troubleshooting': '✧',
                  'Manual Library': '▤'
                }[item]}
              </span>
              {item}
            </button>
          ))}
        </nav>

        <div className="sidebar-bottom">
          <div className="system-status">
            <span className="status-dot"></span>
            AI SERVICE
            <strong>LOCAL</strong>
          </div>
          <small>MACHINEX-AI v1.0.0</small>
        </div>
      </aside>

      <main className="main-content">

        <header className="topbar">
          <div>
            <p>INDUSTRIAL INTELLIGENCE PLATFORM</p>
            <h1>{active}</h1>
          </div>

          <div className="user-profile">
            <div className="avatar">M</div>
            <div>
              <strong>Technician Workspace</strong>
              <small>Administrator</small>
            </div>
          </div>
        </header>

        <section className="welcome">
          <div>
            <span className="eyebrow">
              INTELLIGENT MAINTENANCE SYSTEM
            </span>
            <h2>Welcome to <span>MACHINEX-AI</span></h2>
            <p>
              Contextualized field repair intelligence powered by
              industrial manuals and local AI.
            </p>
          </div>
          <div className="welcome-symbol">⚙</div>
        </section>

        <section className="stats-grid">

          <div className="stat-card">
            <span>◈</span>
            <p>AI ENGINE</p>
            <h3>Qwen 2.5</h3>
            <small>Local language model</small>
          </div>

          <div className="stat-card">
            <span>▤</span>
            <p>KNOWLEDGE BASE</p>
            <h3>PDF Manuals</h3>
            <small>Semantic indexing enabled</small>
          </div>

          <div className="stat-card">
            <span>⌘</span>
            <p>VECTOR SEARCH</p>
            <h3>768 Dimensions</h3>
            <small>Ollama embeddings</small>
          </div>

          <div className="stat-card">
            <span>●</span>
            <p>EQUIPMENT RECORDS</p>
            <h3 className="online">
              {equipmentList.length}
            </h3>
            <small>Loaded from MySQL</small>
          </div>

        </section>

        <section className="workspace-grid">

          <div className="panel ai-panel">

            <div className="panel-heading">
              <div>
                <span className="eyebrow">
                  MACHINEX INTELLIGENCE
                </span>
                <h2>AI Troubleshooting</h2>
              </div>
              <span className="ai-tag">AI POWERED</span>
            </div>

            <p className="panel-description">
              Select your machinery and ask questions.
              AI uses equipment context and retrieved manual evidence.
            </p>

            <form onSubmit={askAI}>

              <label htmlFor="equipment">
                SELECT EQUIPMENT
              </label>

              <select
                id="equipment"
                value={selectedEquipment}
                onChange={e => {
                  setSelectedEquipment(e.target.value)
                  setAnswer(null)
                }}
                disabled={equipmentLoading || equipmentList.length === 0}
              >
                <option value="">
                  {equipmentLoading
                    ? 'Loading equipment...'
                    : 'Select equipment'}
                </option>

                {equipmentList.map(item => (
                  <option key={item.id} value={String(item.id)}>
                    {item.equipmentName} - {item.modelNumber}
                  </option>
                ))}
              </select>

              {currentEquipment && (
                <div className="upload-info">
                  <strong>Selected Equipment Details</strong>
                  <p>Equipment ID: {currentEquipment.id}</p>
                  <p>Manufacturer: {currentEquipment.manufacturer}</p>
                  <p>Model: {currentEquipment.modelNumber}</p>
                  <p>Location: {currentEquipment.location}</p>
                  <p>Status: {currentEquipment.status}</p>
                </div>
              )}

              <label htmlFor="question">
                YOUR QUESTION
              </label>

              <textarea
                id="question"
                value={question}
                onChange={e => setQuestion(e.target.value)}
                placeholder="Example: What should be recorded when the pressure indicator is unstable?"
                rows="4"
              />

              <button
                className="primary-button"
                disabled={loading || equipmentLoading || !selectedEquipment}
              >
                {loading
                  ? 'Analysing manuals...'
                  : '✧ Ask MACHINEX AI'}
              </button>

            </form>

            {answer && (
              <div className="answer-box">

                <h3>AI Generated Response</h3>

                <p className="answer-text">
                  {answer.answer}
                </p>

                {answer.equipment && (
                  <div className="upload-info">
                    <strong>AI Equipment Context</strong>
                    <p>{answer.equipment.equipment_name}</p>
                    <p>{answer.equipment.manufacturer}</p>
                    <p>{answer.equipment.model_number}</p>
                  </div>
                )}

                <h4>Retrieved Sources</h4>

                {answer.sources?.map((source, index) => (
                  <div className="source-item" key={index}>
                    <strong>{source.manual_name}</strong>
                    <span>Page {source.page_number}</span>
                    <small>
                      Similarity: {
                        (source.similarity_score * 100).toFixed(1)
                      }%
                    </small>
                  </div>
                ))}

                <small className="disclaimer">
                  Verify findings against the approved manual and
                  refer maintenance decisions to authorized personnel.
                </small>

              </div>
            )}

          </div>

          <div className="panel upload-panel">

            <div className="panel-heading">
              <div>
                <span className="eyebrow">
                  KNOWLEDGE MANAGEMENT
                </span>
                <h2>Manual Ingestion</h2>
              </div>
              <span className="upload-icon">⇧</span>
            </div>

            <p className="panel-description">
              Upload PDF equipment manuals to extract, chunk and index
              their content for AI-powered search.
            </p>

            <form onSubmit={uploadManual}>

              <label htmlFor="manual">
                SELECT PDF MANUAL
              </label>

              <input
                id="manual"
                type="file"
                accept=".pdf,application/pdf"
                onChange={e => setFile(e.target.files[0] || null)}
              />

              {file && (
                <p className="selected-file">
                  Selected: {file.name}
                </p>
              )}

              <button
                className="primary-button"
                disabled={
                  uploading ||
                  equipmentLoading ||
                  !selectedEquipment
                }
              >
                {uploading
                  ? 'Processing PDF...'
                  : '⇧ Upload & Index Manual'}
              </button>

            </form>

            <div className="upload-info">
              <strong>Supported format</strong>
              <p>PDF documents · Maximum 20 MB</p>
              <p>Text extraction · Chunking · Embedding</p>
              {currentEquipment && (
                <>
                  <p>Equipment: {currentEquipment.equipmentName}</p>
                  <p>Model: {currentEquipment.modelNumber}</p>
                </>
              )}
            </div>

          </div>

        </section>

        {message && (
          <div className="message-box">
            {message}
            <button onClick={() => setMessage('')}>
              Dismiss
            </button>
          </div>
        )}

        <footer>
          MACHINEX-AI © 2026 · Contextualized Industrial Field Repair Intelligence
        </footer>

      </main>
    </div>
  )
}

export default App