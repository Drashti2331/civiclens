import { useState } from 'react'
import heroImg from './assets/hero.png'
import reactLogo from './assets/react.svg'
import viteLogo from './assets/vite.svg'
import './App.css'
function App() {
  const features = ['Report an issue', 'Track your complaint', 'See issues on a map']

  return (
    <main className="min-h-screen bg-slate-100 p-8 text-center">
      <h1 className="text-4xl font-bold text-emerald-700">CivicLens</h1>
      <p className="mt-2 text-slate-600">AI-powered civic issue reporting</p>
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
