import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router'
import api from '../api'

const cards = [
  ['Report an issue', 'Add a photo and location.'],
  ['My complaints', 'Follow the status of your reports.'],
  ['Issue map', 'See problems reported nearby.'],
]

function Dashboard() {
  const [user, setUser] = useState(null)
  const navigate = useNavigate()

  useEffect(() => {
    api
      .get('/api/auth/me')
      .then((response) => setUser(response.data))
      .catch(() => {
        localStorage.removeItem('token')
        navigate('/login')
      })
  }, [navigate])

  function logout() {
    localStorage.removeItem('token')
    navigate('/login')
  }

  if (!user) return <p className="p-8 text-center">Loading…</p>

  return (
    <div className="min-h-screen bg-slate-50 text-slate-800">
      <header className="flex items-center justify-between bg-emerald-800 px-6 py-4 text-white">
        <span className="text-xl font-bold">CivicLens</span>
        <button onClick={logout} className="rounded-lg border border-white/40 px-4 py-1.5 text-sm hover:bg-white/10">
          Log out
        </button>
      </header>
      <main className="mx-auto max-w-4xl p-6">
        <h1 className="text-3xl font-semibold">Welcome, {user.name}</h1>
        <p className="mt-2 inline-block rounded-full bg-emerald-100 px-3 py-1 text-sm capitalize text-emerald-800">
          {user.role}
        </p>
        <div className="mt-8 grid gap-4 sm:grid-cols-3">
          {cards.map(([title, text]) => (
            <article key={title} className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
              <h2 className="font-semibold">{title}</h2>
              <p className="mt-1 text-sm text-slate-600">{text}</p>
              <p className="mt-4 text-xs font-medium text-amber-700">Coming soon</p>
            </article>
          ))}
        </div>
      </main>
    </div>
  )
}

export default Dashboard