from pydantic import BaseModel
from typing import List, Optional

class User(BaseModel):
    id: Optional[str] = None
    email: Optional[str] = None
    name: Optional[str] = "Unknown"
    role: Optional[str] = "voyageur"
    liked_events: List[str] = []
