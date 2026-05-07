from pydantic import BaseModel

class recolte(BaseModel):
    id : int
    ruche_id : int 
    quantite : float
    date : str