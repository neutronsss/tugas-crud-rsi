from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.repositories.event_repository import EventRepository
from app.schemas.event_schema import EventCreate

# inisialisasi repository
event_repo = EventRepository()

class EventService:
    def get_all_events(self, db: Session):
        return event_repo.get_all(db)
    
    def get_event_by_id(self, db: Session, event_id: int):
        event = event_repo.get_by_id(db, event_id)
        if not event:
            raise HTTPException(status_code=404, detail="Event not found")
        return event
    
    def create_event(self, db: Session, event: EventCreate):
        if event.ended_at <= event.started_at:
            raise HTTPException(status_code=400, detail="Tanggal selesai harus lebih besar dari tanggal mulai")
        return event_repo.create(db, event)
    
    def delete_event(self, db: Session, event_id: int):
        event = self.get_event_by_id(db, event_id)
        return event_repo.delete(db, event)
    