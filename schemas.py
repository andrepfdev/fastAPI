from pydantic import BaseModel

class NotaBase(BaseModel):
    nome_aluno: str
    disciplina: str
    nota: float
    semestre: str

class NotaCreate(NotaBase):
    pass

class Nota(NotaBase):
    id: int

    class Config:
        from_attributes = True
