from pydantic import BaseModel
from typing import Optional

class Event(BaseModel):
    id: str
    title: str
    description: str
    category: str
    location: Optional[str] = "Unknown"
    image: Optional[str] = None
    price: Optional[float] = None
