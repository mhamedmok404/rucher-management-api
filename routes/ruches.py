from fastapi import APIRouter, HTTPException
from models.ruche import ruche
from sqlalchemy.orm import Session
from db import SessionLocal

router = APIRouter()

@router.post("/")
def creer_ruche(nom: str, etat: str, rucher_id: int):
    d_b: Session = SessionLocal()

    # Vérification si la ruche existe
    from models.rucher import rucher
    ru = d_b.query(rucher).filter(rucher.id == rucher_id).first()
    if not ru:
        raise HTTPException(status_code=404, detail=f"le rucher numéro {rucher_id} n'existe pas")
    
    nouvelle_ruche = ruche(
        nom=nom,
        etat=etat,
        rucher_id=rucher_id
    )
    d_b.add(nouvelle_ruche)
    d_b.commit()
    d_b.refresh(nouvelle_ruche)
    return nouvelle_ruche

@router.get("/")
def get_ruches():
    d_b: Session = SessionLocal()
    return d_b.query(ruche).all()

@router.get("/{id}")
def get_ruche(id: int):
    d_b: Session = SessionLocal()
    ru = d_b.query(ruche).filter(ruche.id == id).first()
    if ru: return ru
    else: raise HTTPException(status_code=404, detail="ruche non trouvée")

@router.put("/{id}")
def modifier_ruche(id: int, nom: str, etat: str, rucher_id: int):
    d_b: Session = SessionLocal()
    ru = d_b.query(ruche).filter(ruche.id == id).first()
    if not ru:
        raise HTTPException(status_code=404, detail="ruche non trouvée")
    ru.nom = nom
    ru.etat = etat
    ru.rucher_id = rucher_id
    d_b.commit()
    return d_b.query(ruche).filter(ruche.id == id).first()

@router.delete("/{id}")
def delete_ruche(id: int):
    d_b: Session = SessionLocal()
    ru = d_b.query(ruche).filter(ruche.id == id).first()
    if not ru:
        raise HTTPException(status_code=404, detail="ruche non trouvée")
    d_b.delete(ru)
    d_b.commit()
    return {"message": f"ruche numéro {id} est supprimée"}

#trouver les ruches du meme rucher
@router.get("/rucher/{rucher_id}")
def get_ruches_par_rucher(rucher_id: int):
    d_b: Session = SessionLocal()
    
    # Vérifier si le rucher existe
    from models.rucher import rucher
    ru = d_b.query(rucher).filter(rucher.id == rucher_id).first()
    if not ru:
        raise HTTPException(status_code=404, detail=f"le rucher numéro {rucher_id} n'existe pas")
    
    # Retourner toutes les ruches de ce rucher
    ruches = d_b.query(ruche).filter(ruche.rucher_id == rucher_id).all()
    return ruches
