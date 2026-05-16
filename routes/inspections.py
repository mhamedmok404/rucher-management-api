from fastapi import APIRouter, HTTPException
from models.inspection import inspection
from sqlalchemy.orm import Session
from db import SessionLocal

router = APIRouter()

@router.post("/")
def creer_inspection(ruche_id: int, date: str, etat: str, observation: str):
    d_b: Session = SessionLocal()
    # Vérification si la ruche existe
    from models.ruche import ruche
    ru = d_b.query(ruche).filter(ruche.id == ruche_id).first()
    if not ru:
        raise HTTPException(status_code=404, detail=f"la ruche numéro {ruche_id} n'existe pas")
    
    nouvelle_inspection = inspection(
        ruche_id=ruche_id,
        date=date,
        etat=etat,
        observation=observation
    )
    d_b.add(nouvelle_inspection)
    d_b.commit()
    d_b.refresh(nouvelle_inspection)
    return nouvelle_inspection

@router.get("/")
def get_inspections():
    d_b: Session = SessionLocal()
    return d_b.query(inspection).all()

@router.get("/{id}")
def get_inspection(id: int):
    d_b: Session = SessionLocal()
    ins = d_b.query(inspection).filter(inspection.id == id).first()
    if ins: return ins
    else: raise HTTPException(status_code=404, detail="inspection non trouvée")

@router.put("/{id}")
def modifier_inspection(id: int, ruche_id: int, date: str, etat: str, observation: str):
    d_b: Session = SessionLocal()
    ins = d_b.query(inspection).filter(inspection.id == id).first()
    if not ins:
        raise HTTPException(status_code=404, detail="inspection non trouvée")
    ins.ruche_id = ruche_id
    ins.date = date
    ins.etat = etat
    ins.observation = observation
    d_b.commit()
    return d_b.query(inspection).filter(inspection.id == id).first()

@router.delete("/{id}")
def delete_inspection(id: int):
    d_b: Session = SessionLocal()
    ins = d_b.query(inspection).filter(inspection.id == id).first()
    if not ins:
        raise HTTPException(status_code=404, detail="inspection non trouvée")
    d_b.delete(ins)
    d_b.commit()
    return {"message": f"inspection numéro {id} est supprimée"}