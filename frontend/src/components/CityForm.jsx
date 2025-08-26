import { useState } from 'react'

export default function CityForm({ onSubmit }) {
  const [city, setCity] = useState('Karachi')
  const [country, setCountry] = useState('Pakistan')
  const [date, setDate] = useState('')

  return (
    <form onSubmit={(e)=>{e.preventDefault(); onSubmit({city, country, date})}} style={{display:'grid', gap:8}}>
      <input value={city} onChange={e=>setCity(e.target.value)} placeholder="City" required />
      <input value={country} onChange={e=>setCountry(e.target.value)} placeholder="Country" required />
      <input type="date" value={date} onChange={e=>setDate(e.target.value)} />
      <button type="submit">Get Timings</button>
    </form>
  )
}
