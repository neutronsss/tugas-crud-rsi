from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# DTO dasar
class EventBase(BaseModel):
    name: str
    description: Optional[str] = None
    quota: int
    started_at: datetime
    ended_at: datetime

# DTO untuk post
class EventCreate(EventBase):
    pass

#DTO untuk response
class EventResponse(EventBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
