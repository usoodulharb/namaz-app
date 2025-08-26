from pydantic import BaseModel
import os

class Settings(BaseModel):
    DB_HOST: str = os.getenv("DB_HOST", "postgres")
    DB_PORT: int = int(os.getenv("DB_PORT", "5432"))
    DB_USER: str = os.getenv("DB_USER", "namazuser")
    DB_PASS: str = os.getenv("DB_PASS", "namazpass")
    DB_NAME: str = os.getenv("DB_NAME", "namazdb")
    ALADHAN_BASE: str = os.getenv("ALADHAN_BASE", "https://api.aladhan.com/v1")

settings = Settings()
