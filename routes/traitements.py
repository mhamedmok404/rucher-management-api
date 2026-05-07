from fastapi import APIRouter
from models.traitement import traitement

traitements=[]
router=APIRouter()

@router.post("/")
def creer_traitement(traitement: traitement):
    traitements.append(traitement)
    return traitements

@router.get("/{id}", response_model=traitement)
def get_traitement(id : int) -> traitement:
    return traitements[id]

@router.delete("/{id}")
def delete_traitement(id :int ):
    traitements.pop(id)
    return("traitement numero", id , " est supprime")