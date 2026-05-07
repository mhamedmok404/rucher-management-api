from pydantic import BaseModel

class traitement(BaseModel):
    id : int
    ruche_id : int
    type_traitement: str
    date :str
    description :str