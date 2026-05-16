from fastapi import APIRouter, HTTPException
from models.rucher import rucher

from sqlalchemy.orm import Session

from db import SessionLocal

router = APIRouter()

@router.post("/")
def creer_rucher( nom: str, localisation: str):
    d_b: Session = SessionLocal()
    nouveau_rucher = rucher(
        nom=nom,
        localisation=localisation
    )
    d_b.add(nouveau_rucher)
    d_b.commit()
    d_b.refresh(nouveau_rucher)
    return nouveau_rucher

@router.get("/")
def get_ruchers():
    d_b: Session = SessionLocal()
    return d_b.query(rucher).all()



@router.get("/{id}")
def get_rucher(id : int) :
    d_b: Session =SessionLocal()
    ru=d_b.query(rucher).filter(rucher.id==id ).first()
    if ru : return ru 
    else: raise HTTPException(status_code= 404, detail="rucher non trouve")

@router.put("/{id}")
def modifier_rucher(id: int, nom:str, localisation: str):
    d_b: Session =SessionLocal()
    ru=d_b.query(rucher).filter(rucher.id==id ).first()
    ru.nom= nom
    ru.localisation= localisation
    d_b.commit()
    return d_b.query(rucher).filter(rucher.id==id ).first()


@router.delete("/rucher/{id}")
def delete_rucher(id :int ):
    d_b : Session= SessionLocal()
    ru=d_b.query(rucher).filter(rucher.id ==id ).first()
    d_b.delete(ru)
    d_b.commit()
    return("rucher numero", id , " est supprime")