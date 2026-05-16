from fastapi import APIRouter, HTTPException
from models.traitement import traitement
from sqlalchemy.orm import Session
from db import SessionLocal

router = APIRouter()

@router.post("/")
def creer_traitement(ruche_id: int, type_traitement: str, date: str, description: str):
    d_b: Session = SessionLocal()
    # Vérification si la ruche existe
    from models.ruche import ruche
    ru = d_b.query(ruche).filter(ruche.id == ruche_id).first()
    if not ru:
        raise HTTPException(status_code=404, detail=f"la ruche numéro {ruche_id} n'existe pas")
    
    nouveau_traitement = traitement(
        ruche_id=ruche_id,
        type_traitement=type_traitement,
        date=date,
        description=description
    )
    d_b.add(nouveau_traitement)
    d_b.commit()
    d_b.refresh(nouveau_traitement)
    return nouveau_traitement

@router.get("/")
def get_traitements():
    d_b: Session = SessionLocal()
    return d_b.query(traitement).all()

@router.get("/{id}")
def get_traitement(id: int):
    d_b: Session = SessionLocal()
    tr = d_b.query(traitement).filter(traitement.id == id).first()
    if tr: return tr
    else: raise HTTPException(status_code=404, detail="traitement non trouvé")

@router.put("/{id}")
def modifier_traitement(id: int, ruche_id: int, type_traitement: str, date: str, description: str):
    d_b: Session = SessionLocal()
    tr = d_b.query(traitement).filter(traitement.id == id).first()
    if not tr:
        raise HTTPException(status_code=404, detail="traitement non trouvé")
    tr.ruche_id = ruche_id
    tr.type_traitement = type_traitement
    tr.date = date
    tr.description = description
    d_b.commit()
    return d_b.query(traitement).filter(traitement.id == id).first()

@router.delete("/{id}")
def delete_traitement(id: int):
    d_b: Session = SessionLocal()
    tr = d_b.query(traitement).filter(traitement.id == id).first()
    if not tr:
        raise HTTPException(status_code=404, detail="traitement non trouvé")
    d_b.delete(tr)
    d_b.commit()
    return {"message": f"traitement numéro {id} est supprimé"}