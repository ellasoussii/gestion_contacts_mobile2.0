from sqlalchemy import create_engine

DATABASE_URL = "postgresql://secret:secret@localhost/contacts_db"
engine = create_engine(DATABASE_URL)

try:
    with engine.connect() as conn:
        print("Connexion OK ✅")
except Exception as e:
    print("Erreur :", e)
