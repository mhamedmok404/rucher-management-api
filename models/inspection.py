from pydantic import BaseModel

class inspection(BaseModel):
    id : int 
    ruche_id : int
    date : str
    etat : str
    observation : str