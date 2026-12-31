import { useState } from 'react'
import { Link, useNavigate } from 'react-router'
import api from '../api'

const inputStyle =
  'mt-1 w-full rounded-lg border border-slate-300 bg-white px-3 py-2.5 outline-none focus:border-emerald-600 focus:ring-2 focus:ring-emerald-200'

function errorMessage(err) {
  if (!err.response) return 'No reply from the server. Check that the backend is running and look at its terminal.'
  const { detail } = err.response.data ?? {}
  if (typeof detail === 'string') return detail
  if (Array.isArray(detail)) return detail.map((d) => `${d.loc.at(-1)}: ${d.msg}`).join('. ')
  return `Server error (${err.response.status}). Check the backend terminal.`
}

function AuthPage({ mode }) {
  const isRegister = mode === 'register'
  const [form, setForm] = useState({ name: '', email: '', password: '' })
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)
  const navigate = useNavigate()

  const handleChange = (event) =>
    setForm({ ...form, [event.target.name]: event.target.value })

  async function handleSubmit(event) {
    event.preventDefault()
    setError('')
    setBusy(true)
    try {
      if (isRegister) await api.post('/api/auth/register', form)
      const login = new URLSearchParams({ username: form.email, password: form.password })
      const { data } = await api.post('/api/auth/login', login)
      localStorage.setItem('token', data.access_token)
      navigate('/')
    } catch (err) {
      setError(errorMessage(err))
    } finally {
      setBusy(false)
    }
  }

  const fields = [
    ...(isRegister ? [{ name: 'name', label: 'Full name', type: 'text', minLength: 2 }] : []),
    { name: 'email', label: 'Email', type: 'email' },
    { name: 'password', label: 'Password', type: 'password', minLength: 8 },
  ]

  return (
    <main className="grid min-h-screen bg-slate-50 text-slate-800 md:grid-cols-2">
      <section className="flex flex-col justify-center bg-gradient-to-br from-emerald-700 to-teal-900 p-8 text-white md:p-16">
        <h1 className="text-4xl font-bold">CivicLens</h1>
        <p className="mt-3 max-w-sm text-lg text-emerald-100">
          Spot a problem in your city. Report it and follow it until it is fixed.
        </p>
      </section>

      <section className="flex items-center justify-center p-6">
        <form onSubmit={handleSubmit} className="w-full max-w-sm space-y-4 rounded-2xl bg-white p-8 shadow-xl">
          <h2 className="text-2xl font-semibold">{isRegister ? 'Create your account' : 'Welcome back'}</h2>
          {fields.map(({ name, label, ...props }) => (
            <label key={name} className="block text-sm font-medium">
              {label}
              <input {...props} name={name} value={form[name]} onChange={handleChange} className={inputStyle} required />
            </label>
          ))}
          {isRegister && <p className="text-xs text-slate-500">Use at least 8 characters for the password.</p>}
          {error && <p role="alert" className="rounded-lg bg-red-50 p-3 text-sm text-red-700">{error}</p>}
          <button disabled={busy} className="w-full rounded-lg bg-emerald-700 py-2.5 font-medium text-white hover:bg-emerald-800 disabled:opacity-50">
            {busy ? 'Please wait…' : isRegister ? 'Register' : 'Log in'}
          </button>
          <Link className="block text-center text-sm text-emerald-700 hover:underline" to={isRegister ? '/login' : '/register'}>
            {isRegister ? 'I already have an account' : 'Create an account'}
          </Link>
        </form>
      </section>
    </main>
  )
}

export default AuthPage