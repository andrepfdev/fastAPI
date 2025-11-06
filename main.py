from fastapi import FastAPI, HTTPException
from typing import List
import schemas

app = FastAPI(title="API de Notas de Alunos")

# Dados mockados - simulando um banco de dados em memória
notas_db = {
    1: {
        "id": 1,
        "nome_aluno": "Maria Silva",
        "disciplina": "Matemática",
        "nota": 9.5,
        "semestre": "2025.1"
    },
    2: {
        "id": 2,
        "nome_aluno": "João Santos",
        "disciplina": "Física",
        "nota": 8.0,
        "semestre": "2025.1"
    },
    3: {
        "id": 3,
        "nome_aluno": "Ana Paula",
        "disciplina": "Química",
        "nota": 7.5,
        "semestre": "2025.1"
    }
}

# Contador para gerar IDs únicos
next_id = 4

@app.get("/")
async def read_root():
    return {"message": "API de Notas de Alunos (Dados Mockados)"}

@app.post("/notas/", response_model=schemas.Nota)
def criar_nota(nota: schemas.NotaCreate):
    global next_id
    nova_nota = {
        "id": next_id,
        "nome_aluno": nota.nome_aluno,
        "disciplina": nota.disciplina,
        "nota": nota.nota,
        "semestre": nota.semestre
    }
    notas_db[next_id] = nova_nota
    next_id += 1
    return nova_nota

@app.get("/notas/", response_model=List[schemas.Nota])
def listar_notas(skip: int = 0, limit: int = 100):
    notas_lista = list(notas_db.values())
    return notas_lista[skip : skip + limit]

@app.get("/notas/{nota_id}", response_model=schemas.Nota)
def obter_nota(nota_id: int):
    if nota_id not in notas_db:
        raise HTTPException(status_code=404, detail="Nota não encontrada")
    return notas_db[nota_id]

@app.put("/notas/{nota_id}", response_model=schemas.Nota)
def atualizar_nota(nota_id: int, nota: schemas.NotaCreate):
    if nota_id not in notas_db:
        raise HTTPException(status_code=404, detail="Nota não encontrada")
    
    nota_atualizada = {
        "id": nota_id,
        "nome_aluno": nota.nome_aluno,
        "disciplina": nota.disciplina,
        "nota": nota.nota,
        "semestre": nota.semestre
    }
    notas_db[nota_id] = nota_atualizada
    return nota_atualizada

@app.delete("/notas/{nota_id}", response_model=schemas.Nota)
def deletar_nota(nota_id: int):
    if nota_id not in notas_db:
        raise HTTPException(status_code=404, detail="Nota não encontrada")
    
    nota_deletada = notas_db[nota_id]
    del notas_db[nota_id]
    return nota_deletada