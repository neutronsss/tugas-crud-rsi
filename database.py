import os
from dotenv import load_dotenv
from sqlalchemy import create_engine # <-- Diperbaiki
from sqlalchemy.orm import sessionmaker

# load file .env
load_dotenv()

# ambil URL dari .env
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()