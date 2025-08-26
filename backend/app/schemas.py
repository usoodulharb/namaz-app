from pydantic import BaseModel
from typing import Optional

class Query(BaseModel):
    city: str
    country: str
    date: Optional[str] = None   # <-- string instead of datetime.date
