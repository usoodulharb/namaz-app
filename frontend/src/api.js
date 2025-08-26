// API base URL (agar .env file me VITE_API_BASE define hai to use, warna empty string)
const API_BASE = import.meta.env.VITE_API_BASE || "";

export async function fetchTimings(city, country, isoDate) {
  const body = { city, country };

  if (isoDate) {
    // Convert MM/DD/YYYY → YYYY-MM-DD
    const d = new Date(isoDate);
    body.date = d.toISOString().split("T")[0]; // e.g. "2025-08-25"
  }

  const res = await fetch(`${API_BASE}/api/timings`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });

  if (!res.ok) throw new Error(await res.text());
  return res.json();
}
