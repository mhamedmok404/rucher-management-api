from sqlalchemy import Column, Integer, Float, String
from db import Base

class recolte(Base):
    __tablename__ = "recoltes"
    id = Column(Integer, primary_key=True, index=True)
    ruche_id = Column(Integer)
    quantite = Column(Float)
    date = Column(String(50))