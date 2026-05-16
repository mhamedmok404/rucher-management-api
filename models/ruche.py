from sqlalchemy import Column, Integer, String
from db import Base

class ruche(Base):
    __tablename__ = "ruches"
    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String(100))
    etat = Column(String(100))
    rucher_id = Column(Integer)