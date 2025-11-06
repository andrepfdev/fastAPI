from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import SessionLocal, engine
from models import Base
import crud, schemas

Base.metadata.create_all(bind=engine)

app = FastAPI(title="API de Notas de Alunos")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
async def read_root():
    return {"message": "API de Notas de Alunos"}

@app.post("/notas/", response_model=schemas.Nota)
def criar_nota(nota: schemas.NotaCreate, db: Session = Depends(get_db)):
    return crud.create_nota(db=db, nota=nota)

@app.get("/notas/", response_model=List[schemas.Nota])
def listar_notas(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    notas = crud.get_notas(db, skip=skip, limit=limit)
    return notas

@app.get("/notas/{nota_id}", response_model=schemas.Nota)
def obter_nota(nota_id: int, db: Session = Depends(get_db)):
    db_nota = crud.get_nota(db, nota_id=nota_id)
    if db_nota is None:
        raise HTTPException(status_code=404, detail="Nota não encontrada")
    return db_nota

@app.put("/notas/{nota_id}", response_model=schemas.Nota)
def atualizar_nota(nota_id: int, nota: schemas.NotaCreate, db: Session = Depends(get_db)):
    db_nota = crud.update_nota(db, nota_id=nota_id, nota=nota)
    if db_nota is None:
        raise HTTPException(status_code=404, detail="Nota não encontrada")
    return db_nota

@app.delete("/notas/{nota_id}", response_model=schemas.Nota)
def deletar_nota(nota_id: int, db: Session = Depends(get_db)):
    db_nota = crud.delete_nota(db, nota_id=nota_id)
    if db_nota is None:
        raise HTTPException(status_code=404, detail="Nota não encontrada")
    return db_nota