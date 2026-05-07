from pydantic import BaseModel

class ruche(BaseModel):
    id : int
    nom_ruche : str
    etat : str
    rucher_id : int