from fastapi import APIRouter
from models.recolte import recolte

recoltes=[]
router=APIRouter()

@router.post("/recolte")
def creer_recolte(recolte: recolte):
    recoltes.append(recolte)
    return recoltes

@router.get("/{id}", response_model=recolte)
def get_recolte(id : int) -> recolte:
    return recoltes[id]

@router.delete("/{id}")
def delete_recolte(id :int ):
    recoltes.pop(id)
    return{"recolte numero", id , " est supprime"}