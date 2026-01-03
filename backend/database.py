from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql://secret:secret@localhost/contacts_db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"client_encoding": "utf8"}  # important
)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()  # ← Base UNIQUE pour tout le projet

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
