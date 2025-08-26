from sqlalchemy import Column, Integer, String, Date
from .db import Base

class PrayerCache(Base):
    __tablename__ = "prayer_cache"
    id = Column(Integer, primary_key=True, index=True)
    city = Column(String, index=True)
    country = Column(String, index=True)
    date = Column(Date, index=True)
    fajr = Column(String)
    dhuhr = Column(String)
    asr = Column(String)
    maghrib = Column(String)
    isha = Column(String)
