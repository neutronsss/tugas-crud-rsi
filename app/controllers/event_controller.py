from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.schemas.event_schema import EventCreate, EventResponse
from app.services.event_services import EventService
from database import get_db

router = APIRouter(prefix="/api/events", tags=["events"])
event_service = EventService()

@router.get("/", response_model=List[EventResponse])
def get_events(db: Session = Depends(get_db)):
    return event_service.get_all_events(db)

@router.get("/{event_id}", response_model=EventResponse)
def get_event(event_id: int, db: Session = Depends(get_db)):
    return event_service.get_event_by_id(db, event_id)

@router.post("/", response_model=EventResponse, status_code=201)
def create_event(event: EventCreate, db: Session = Depends(get_db)):
    return event_service.create_event(db, event)

@router.delete("/{event_id}")
def delete_event(event_id: int, db: Session = Depends(get_db)):
    event_service.delete_event(db, event_id)
    return {"message": "Event deleted successfully"}