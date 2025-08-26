import requests
from datetime import date
from .settings import settings

# simple wrapper for Aladhan daily timings

def get_timings(city: str, country: str, on_date: date | None):
    if on_date is None:
        url = f"{settings.ALADHAN_BASE}/timingsByCity"
        params = {"city": city, "country": country}
    else:
        # dd-mm-yyyy format
        dmy = on_date.strftime("%d-%m-%Y")
        url = f"{settings.ALADHAN_BASE}/timingsByCity/{dmy}"
        params = {"city": city, "country": country}

    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    data = r.json()["data"]["timings"]
    # return 5 key prayers
    return {
        "fajr": data["Fajr"],
        "dhuhr": data["Dhuhr"],
        "asr": data["Asr"],
        "maghrib": data["Maghrib"],
        "isha": data["Isha"],
    }
