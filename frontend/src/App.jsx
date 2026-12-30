import axios from 'axios'
import { useEffect, useState } from 'react'

const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000'

function App() {
  const [status, setStatus] = useState('Checking...')
  const features = ['Report an issue', 'Track your complaint', 'See issues on a map']

  useEffect(() => {
    axios
      .get(`${API_URL}/api/health`, { timeout: 5000 })
      .then((response) => setStatus(response.data.status === 'ok' ? 'Connected' : 'Unexpected reply'))
      .catch(() => setStatus('Not connected'))
  }, [])

  return (
    <main className="min-h-screen bg-slate-100 p-8 text-center">
      <h1 className="text-4xl font-bold text-emerald-700">CivicLens</h1>
      <p className="mt-2 text-slate-600">AI-powered civic issue reporting</p>
      <p className="mt-4 font-medium text-slate-800">Backend: {status}</p>
      <ul className="mx-auto mt-6 max-w-sm space-y-3">
        {features.map((feature) => (
          <li key={feature} className="rounded-lg bg-white p-4 text-slate-800 shadow">
            {feature}
          </li>
        ))}
      </ul>
    </main>
  )
}

export default App