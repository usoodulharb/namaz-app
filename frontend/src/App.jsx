import { useState } from 'react'
import CityForm from './components/CityForm'
import DayTable from './components/DayTable'
import { fetchTimings } from './api'

export default function App(){
  const [data, setData] = useState(null)
  const [error, setError] = useState('')
  const onSubmit = async ({city, country, date}) => {
    setError(''); setData(null)
    try{
      const res = await fetchTimings(city, country, date || undefined)
      setData(res)
    }catch(e){ setError(String(e)) }
  }
  return (
    <div style={{maxWidth: 600, margin:'40px auto', fontFamily:'sans-serif'}}>
      <h1>Namaz Timings</h1>
      <CityForm onSubmit={onSubmit} />
      {error && <p style={{color:'red'}}>{error}</p>}
      <DayTable data={data} />
    </div>
  )
}
