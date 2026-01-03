from fastapi import FastAPI
from routes import users, contacts

# Importations CRITIQUES pour que SQLAlchemy connaisse les modèles
from models import Base, User, Contact   # ← ajoute ça si absent
from database import engine

app = FastAPI()

# Crée les tables AU DÉMARRAGE (doit être après les imports de modèles)
print("Création des tables en cours...")  # ← pour voir dans la console
Base.metadata.create_all(bind=engine)
print("Tables créées (ou déjà existantes) ✅")

app.include_router(users.router)
app.include_router(contacts.router)