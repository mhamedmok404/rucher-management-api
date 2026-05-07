from fastapi import APIRouter
from models.rucher import rucher

router = APIRouter()
ruchers=[]

@router.post("/")
def creer_rucher(rucher: rucher):
    ruchers.append(rucher)
    return ruchers

@router.get("/{id}", response_model=rucher)
def get_rucher(id : int) -> rucher:
    return ruchers[id]

@router.delete("/rucher/{id}")
def delete_rucher(id :int ):
    ruchers.pop(id)
    return("rucher numero", id , " est supprime")