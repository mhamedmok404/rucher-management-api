from fastapi import APIRouter, HTTPException
from models.recolte import recolte
from sqlalchemy.orm import Session
from db import SessionLocal

router = APIRouter()

@router.post("/")
def creer_recolte(ruche_id: int, quantite: float, date: str):
    d_b: Session = SessionLocal()
    
    # Vérification si la ruche existe
    from models.ruche import ruche
    ru = d_b.query(ruche).filter(ruche.id == ruche_id).first()
    if not ru:
        raise HTTPException(status_code=404, detail=f"la ruche numéro {ruche_id} n'existe pas")
    
    nouvelle_recolte = recolte(
        ruche_id=ruche_id,
        quantite=quantite,
        date=date
    )
    d_b.add(nouvelle_recolte)
    d_b.commit()
    d_b.refresh(nouvelle_recolte)
    return nouvelle_recolte

@router.get("/")
def get_recoltes():
    d_b: Session = SessionLocal()
    return d_b.query(recolte).all()

@router.get("/{id}")
def get_recolte(id: int):
    d_b: Session = SessionLocal()
    re = d_b.query(recolte).filter(recolte.id == id).first()
    if re: return re
    else: raise HTTPException(status_code=404, detail="récolte non trouvée")

@router.put("/{id}")
def modifier_recolte(id: int, ruche_id: int, quantite: float, date: str):
    d_b: Session = SessionLocal()
    re = d_b.query(recolte).filter(recolte.id == id).first()
    if not re:
        raise HTTPException(status_code=404, detail="récolte non trouvée")
    re.ruche_id = ruche_id
    re.quantite = quantite
    re.date = date
    d_b.commit()
    return d_b.query(recolte).filter(recolte.id == id).first()

@router.delete("/{id}")
def delete_recolte(id: int):
    d_b: Session = SessionLocal()
    re = d_b.query(recolte).filter(recolte.id == id).first()
    if not re:
        raise HTTPException(status_code=404, detail="récolte non trouvée")
    d_b.delete(re)
    d_b.commit()
    return {"message": f"récolte numéro {id} est supprimée"}