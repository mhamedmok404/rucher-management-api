from sqlalchemy import Column, Integer, String
from db import Base

class traitement(Base):
    __tablename__ = "traitements"
    id = Column(Integer, primary_key=True, index=True)
    ruche_id = Column(Integer)
    type_traitement = Column(String(100))
    date = Column(String(50))
    description = Column(String(255))