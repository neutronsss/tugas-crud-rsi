from sqlalchemy.orm import Session
from app.models import Event
from app.schemas.event_schema import EventCreate

class EventRepository:
    def ger_all(self, db: Session):
        return db.querry(Event).all()
    
    def get_by_id(self, db: Session, event_id: int):
        return db.query(Event).filter(Event.id == event_id).first()
    
    def create(self, db: Session, event: EventCreate):
        db_event = Event(**event.model_dump())
        db.add(db_event)
        db.commit()
        db.refresh(db_event)
        return db_event
    
    def delete(self, db: Session, db_event: Event):
        db.delete(db_event)
        db.commit()
        return True
    
