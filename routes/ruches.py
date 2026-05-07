from fastapi import APIRouter
from models.ruche import ruche

ruches =[]
router=APIRouter()

@router.post("/")
def creer_ruche(ruche: ruche):
    ruches.append(ruche)
    return ruches

@router.get("/{id}", response_model=ruche)
def get_ruche(id : int) -> ruche:
    return ruches[id]

@router.delete("/{id}")
def delete_ruche(id :int ):
    ruches.pop(id)
    return("ruche numero", id , " est supprime")
