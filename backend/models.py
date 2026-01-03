from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base  # ← Utiliser le Base de database.py

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String, unique=True)
    password = Column(String)

class Contact(Base):
    __tablename__ = "contacts"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    name = Column(String)
    surname = Column(String)
    phone = Column(String)
    birthdate = Column(String)
    photo = Column(String)
