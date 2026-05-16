from sqlalchemy import Column, Integer, String
from db import Base

class inspection(Base):
    __tablename__ = "inspections"
    id = Column(Integer, primary_key=True, index=True)
    ruche_id = Column(Integer)
    date = Column(String(50))
    etat = Column(String(100))
    observation = Column(String(255))