from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import Contact
from pydantic import BaseModel

router = APIRouter(prefix="/contacts", tags=["Contacts"])

class ContactCreate(BaseModel):
    user_id: int
    name: str
    surname: str | None = None
    phone: str
    birthdate: str | None = None
    photo: str | None = None

@router.get("/{user_id}")
def get_contacts(user_id: int, db: Session = Depends(get_db)):
    return db.query(Contact).filter(Contact.user_id == user_id).all()

@router.post("")
def add_contact(c: ContactCreate, db: Session = Depends(get_db)):
    contact = Contact(**c.dict())
    db.add(contact)
    db.commit()
    db.refresh(contact)
    return contact

@router.put("/{id}")
def update_contact(id: int, c: ContactCreate, db: Session = Depends(get_db)):
    contact = db.query(Contact).get(id)
    for key, value in c.dict().items():
        setattr(contact, key, value)
    db.commit()
    return contact

@router.delete("/{id}")
def delete_contact(id: int, db: Session = Depends(get_db)):
    contact = db.query(Contact).get(id)
    db.delete(contact)
    db.commit()
    return {"ok": True}
