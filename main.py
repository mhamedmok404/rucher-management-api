from fastapi import FastAPI
from pydantic import BaseModel

#les routes 
from routes import ruchers
from routes import ruches
from routes import recoltes
from routes import inspections
from routes import traitements
from db import engine, Base

app = FastAPI()

# création des tables SQL
Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "API Apiculture 🐝"}


## Connecter les routes
app.include_router(ruchers.router, prefix="/ruchers")
app.include_router(ruches.router, prefix="/ruches")
app.include_router(recoltes.router, prefix="/recoltes")
app.include_router(inspections.router, prefix="/inspections")
app.include_router(traitements.router, prefix="/traitements")
from services.statistiques import router as stats_router
app.include_router(stats_router, prefix="/stats", tags=["Statistiques"])
