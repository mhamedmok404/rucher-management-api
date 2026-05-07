from fastapi import APIRouter
from models.inspection import inspection

router = APIRouter()
inspections=[]
@router.post("/inspection")
def creer_inspection(inspection: inspection):
    inspections.append(inspection)
    return inspections

@router.get("/inspection/{id}", response_model=inspection)
def get_inspection(id : int) -> inspection:
    return inspections[id]

@router.delete("/inspection/{id}")
def delete_ruche(id :int ):
    inspections.pop(id)
    return("inspection numero", id , " est supprime")