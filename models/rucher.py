from pydantic import BaseModel

class rucher(BaseModel):
    id : int
    nom_rucher : str
    localisation : str
    