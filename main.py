from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()



class rucher(BaseModel):
    id : int
    nom_rucher : str
    localisation : str

ruchers =[]
ruches =[]

@app.post("/rucher")
def creer_rucher(rucher: rucher):
    ruchers.append(rucher)
    return ruchers

@app.get("/rucher/{id}", response_model=rucher)
def get_rucher(id : int) -> rucher:
    return ruchers[id]

@app.delete("/rucher/{id}")
def delete_rucher(id :int ):
    ruchers.pop(id)
    return("rucher numero", id , " est supprime")


###################################les ruches
class ruche(BaseModel):
    id : int
    nom_ruche : str
    etat : str
    rucher_id : int

@app.post("/ruche")
def creer_ruche(ruche: ruche):
    ruches.append(ruche)
    return ruches

@app.get("/ruche/{id}", response_model=ruche)
def get_ruche(id : int) -> ruche:
    return ruches[id]

@app.delete("/ruche/{id}")
def delete_ruche(id :int ):
    ruches.pop(id)
    return("ruche numero", id , " est supprime")



############################ L'inspection
inspections=[]
class inspection(BaseModel):
    id : int 
    ruche_id : int
    date : str
    etat : str
    observation : str

@app.post("/inspection")
def creer_inspection(inspection: inspection):
    inspections.append(inspection)
    return inspections

@app.get("/inspection/{id}", response_model=inspection)
def get_inspection(id : int) -> inspection:
    return inspections[id]

@app.delete("/inspection/{id}")
def delete_ruche(id :int ):
    inspections.pop(id)
    return("inspection numero", id , " est supprime")

############################ La Recolte
recoltes=[]
class recolte(BaseModel):
    id : int
    ruche_id : int 
    quantite : float
    date : str


@app.post("/recolte")
def creer_recolte(recolte: recolte):
    recoltes.append(recolte)
    return recoltes

@app.get("/recoltes/{id}", response_model=recolte)
def get_recolte(id : int) -> recolte:
    return recoltes[id]

@app.delete("/ruche/{id}")
def delete_recolte(id :int ):
    recoltes.pop(id)
    return("recolte numero", id , " est supprime")



############################ Traitement
traitements=[]
class traitement(BaseModel):
    id : int
    ruche_id : int
    type_traitement: str
    date :str
    description :str

@app.post("/traitement")
def creer_traitement(traitement: traitement):
    traitements.append(traitements)
    return ruches

@app.get("/traitement/{id}", response_model=traitement)
def get_traitement(id : int) -> traitement:
    return traitements[id]

@app.delete("/traitement/{id}")
def delete_traitement(id :int ):
    traitements.pop(id)
    return("traitement numero", id , " est supprime")

############################Statestique 

#def quantite_totale()

#@app.get("/")
#def root():
 #   return {"hello"}