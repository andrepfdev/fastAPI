from sqlalchemy import Column, Integer, String, Float
from database import Base

class Nota(Base):
    __tablename__ = "notas"

    id = Column(Integer, primary_key=True, index=True)
    nome_aluno = Column(String, index=True)
    disciplina = Column(String, index=True)
    nota = Column(Float)
    semestre = Column(String)