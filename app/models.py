from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Enum
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime
import enum

Base = declarative_base()

# --- 1. Definisi ENUM ---
class ActionEnum(enum.Enum):
    CREATE = "CREATE"
    UPDATE = "UPDATE"
    DELETE = "DELETE"
    LOGIN = "LOGIN"

class EntityEnum(enum.Enum):
    USER = "USER"
    ACCOUNT = "ACCOUNT"
    EVENT = "EVENT"
    REGISTRATION = "REGISTRATION"

# --- 2. Tabel-Tabel ---

class Role(Base):
    __tablename__ = "role"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    accounts = relationship("Account", back_populates="role")

class User(Base):
    __tablename__ = "user"
    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(255), nullable=False)
    last_name = Column(String(255), nullable=False)
    whatsapp = Column(String(30), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    account = relationship("Account", back_populates="user", uselist=False)
    registrations = relationship("Registration", back_populates="user")

class Account(Base):
    __tablename__ = "account"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("user.id"))
    role_id = Column(Integer, ForeignKey("role.id"))
    email = Column(Text, nullable=False)
    username = Column(String(16), nullable=False)
    password = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", back_populates="account")
    role = relationship("Role", back_populates="accounts")
    logs = relationship("Log", back_populates="account")

class Event(Base):
    __tablename__ = "event"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(Text, nullable=False)
    description = Column(Text)
    quota = Column(Integer)
    started_at = Column(DateTime)
    ended_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    registrations = relationship("Registration", back_populates="event")

class Registration(Base):
    __tablename__ = "registration"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("user.id"))
    event_id = Column(Integer, ForeignKey("event.id"))
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="registrations")
    event = relationship("Event", back_populates="registrations")

class Log(Base):
    __tablename__ = "log"
    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, ForeignKey("account.id"))
    action = Column(Enum(ActionEnum), nullable=False)
    ip_address = Column(Text)
    user_agent = Column(Text)
    entity = Column(Enum(EntityEnum), nullable=False)
    entity_id = Column(Integer, nullable=True) # Tanda tanya (?) di ERD berarti nullable=True
    created_at = Column(DateTime, default=datetime.utcnow)

    account = relationship("Account", back_populates="logs")