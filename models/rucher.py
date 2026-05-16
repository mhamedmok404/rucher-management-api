from sqlalchemy import Column, Integer, String

from db import Base

class rucher(Base):
    __tablename__ = "ruchers"
    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String(100))
    localisation = Column(String(100))

    