export default function DayTable({ data }){
  if (!data) return null
  return (
    <table border="1" cellPadding="6">
      <thead>
        <tr><th>Date</th><th>Fajr</th><th>Dhuhr</th><th>Asr</th><th>Maghrib</th><th>Isha</th></tr>
      </thead>
      <tbody>
        <tr>
          <td>{data.date}</td>
          <td>{data.fajr}</td>
          <td>{data.dhuhr}</td>
          <td>{data.asr}</td>
          <td>{data.maghrib}</td>
          <td>{data.isha}</td>
        </tr>
      </tbody>
    </table>
  )
}
