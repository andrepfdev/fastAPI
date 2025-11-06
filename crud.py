from sqlalchemy.orm import Session
import models, schemas

def get_nota(db: Session, nota_id: int):
    return db.query(models.Nota).filter(models.Nota.id == nota_id).first()

def get_notas(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Nota).offset(skip).limit(limit).all()

def create_nota(db: Session, nota: schemas.NotaCreate):
    db_nota = models.Nota(**nota.dict())
    db.add(db_nota)
    db.commit()
    db.refresh(db_nota)
    return db_nota

def update_nota(db: Session, nota_id: int, nota: schemas.NotaCreate):
    db_nota = db.query(models.Nota).filter(models.Nota.id == nota_id).first()
    if db_nota:
        db_nota.nome_aluno = nota.nome_aluno
        db_nota.disciplina = nota.disciplina
        db_nota.nota = nota.nota
        db_nota.semestre = nota.semestre
        db.commit()
        db.refresh(db_nota)
    return db_nota

def delete_nota(db: Session, nota_id: int):
    db_nota = db.query(models.Nota).filter(models.Nota.id == nota_id).first()
    if db_nota:
        db.delete(db_nota)
        db.commit()
    return db_nota
