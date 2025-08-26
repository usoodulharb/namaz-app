from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from datetime import date

from .db import Base, engine, SessionLocal
from .models import PrayerCache
from .schemas import PrayerTimes, Query
from .prayer_client import get_timings

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Namaz API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/healthz")
async def healthz():
    return {"ok": True}

@app.post("/api/timings", response_model=PrayerTimes)
async def timings(q: Query, db: Session = Depends(get_db)):
    target_date = q.date or date.today()

    # check cache
    row = (
        db.query(PrayerCache)
        .filter(
            PrayerCache.city == q.city,
            PrayerCache.country == q.country,
            PrayerCache.date == target_date,
        )
        .first()
    )

    if row:
        return PrayerTimes(
            date=row.date,
            fajr=row.fajr,
            dhuhr=row.dhuhr,
            asr=row.asr,
            maghrib=row.maghrib,
            isha=row.isha,
        )

    # call upstream
    try:
        t = get_timings(q.city, q.country, target_date)
    except Exception as e:
        raise HTTPException(status_code=502, detail=str(e))

    # save cache
    row = PrayerCache(
        city=q.city,
        country=q.country,
        date=target_date,
        **t,
    )
    db.add(row)
    db.commit()

    return PrayerTimes(date=target_date, **t)
