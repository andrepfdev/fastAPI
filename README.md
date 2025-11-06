# 📚 API de Notas de Alunos - FastAPI

Uma API RESTful simples para gerenciar notas de alunos, construída com FastAPI e SQLite.

## 🚀 Instalação e Configuração

### Pré-requisitos
- Python 3.7 ou superior
- pip (gerenciador de pacotes Python)

### Passos para Instalação

1. **Clone ou baixe o projeto**
```bash
cd /home/andre/Dev/fastAPI
```

2. **Instale as dependências**
```bash
pip install fastapi uvicorn sqlalchemy alembic
```

3. **Execute as migrações do banco de dados**
```bash
alembic upgrade head
```

4. **Inicie o servidor**
```bash
uvicorn main:app --reload
```
ou 
```bash
fastapi dev main.py
```

O servidor estará rodando em: `http://localhost:8000`

## 📖 Documentação Interativa

Após iniciar o servidor, acesse:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🎯 Endpoints da API

### 1. **GET /** - Página Inicial
Retorna uma mensagem de boas-vindas.

**Exemplo de resposta:**
```json
{
  "message": "API de Notas de Alunos"
}
```

### 2. **POST /notas/** - Criar Nova Nota
Cria uma nova nota no banco de dados.

**Corpo da requisição (JSON):**
```json
{
  "nome_aluno": "Maria Silva",
  "disciplina": "Matemática",
  "nota": 9.5,
  "semestre": "2025.1"
}
```

**Exemplo de resposta:**
```json
{
  "id": 1,
  "nome_aluno": "Maria Silva",
  "disciplina": "Matemática",
  "nota": 9.5,
  "semestre": "2025.1"
}
```

### 3. **GET /notas/** - Listar Todas as Notas
Retorna uma lista com todas as notas cadastradas.

**Parâmetros opcionais:**
- `skip`: Quantos registros pular (padrão: 0)
- `limit`: Quantidade máxima de registros (padrão: 100)

**Exemplo:** `GET /notas/?skip=0&limit=10`

**Exemplo de resposta:**
```json
[
  {
    "id": 1,
    "nome_aluno": "Maria Silva",
    "disciplina": "Matemática",
    "nota": 9.5,
    "semestre": "2025.1"
  },
  {
    "id": 2,
    "nome_aluno": "João Santos",
    "disciplina": "Física",
    "nota": 8.0,
    "semestre": "2025.1"
  }
]
```

### 4. **GET /notas/{nota_id}** - Buscar Nota por ID
Retorna uma nota específica pelo seu ID.

**Exemplo:** `GET /notas/1`

**Exemplo de resposta:**
```json
{
  "id": 1,
  "nome_aluno": "Maria Silva",
  "disciplina": "Matemática",
  "nota": 9.5,
  "semestre": "2025.1"
}
```

**Erro (se não encontrar):**
```json
{
  "detail": "Nota não encontrada"
}
```

### 5. **PUT /notas/{nota_id}** - Atualizar Nota
Atualiza todos os campos de uma nota existente.

**Exemplo:** `PUT /notas/1`

**Corpo da requisição:**
```json
{
  "nome_aluno": "Maria Silva",
  "disciplina": "Matemática",
  "nota": 10.0,
  "semestre": "2025.1"
}
```

**Exemplo de resposta:**
```json
{
  "id": 1,
  "nome_aluno": "Maria Silva",
  "disciplina": "Matemática",
  "nota": 10.0,
  "semestre": "2025.1"
}
```

### 6. **DELETE /notas/{nota_id}** - Deletar Nota
Remove uma nota do banco de dados.

**Exemplo:** `DELETE /notas/1`

**Exemplo de resposta:**
```json
{
  "id": 1,
  "nome_aluno": "Maria Silva",
  "disciplina": "Matemática",
  "nota": 10.0,
  "semestre": "2025.1"
}
```

## 🧩 Estrutura do Projeto

```
fastAPI/
├── main.py           # Arquivo principal com os endpoints da API
├── database.py       # Configuração da conexão com o banco de dados
├── models.py         # Definição da estrutura da tabela (modelo Nota)
├── schemas.py        # Validação de dados de entrada/saída
├── crud.py           # Operações no banco de dados (Create, Read, Update, Delete)
├── alembic.ini       # Configuração do Alembic (migrações)
├── alembic/          # Pasta com as migrações do banco
└── database.db        # Banco de dados SQLite (criado automaticamente)
```

## 📝 Entendendo o Código (Para Iniciantes em Python)

### O que é FastAPI?
FastAPI é um framework (conjunto de ferramentas) para criar APIs de forma rápida e fácil. Uma API é como um "garçom" que recebe pedidos (requisições) e traz respostas (dados).

### Conceitos Principais

#### 1. **Importações** (linhas iniciais do código)
```python
from fastapi import FastAPI, Depends, HTTPException
```
**O que significa?** Está trazendo ferramentas de outros arquivos para usar no seu código.
- `FastAPI`: A ferramenta principal
- `Depends`: Usado para "injetar" dependências (ex: conexão com banco)
- `HTTPException`: Para retornar erros HTTP

#### 2. **Criando a Aplicação**
```python
app = FastAPI(title="API de Notas de Alunos")
```
**O que significa?** Cria uma nova aplicação FastAPI com um título.

#### 3. **Decoradores (@app.get, @app.post, etc.)**
```python
@app.get("/notas/")
def listar_notas():
    ...
```
**O que significa?** O símbolo `@` é um decorador. Ele "decora" a função abaixo dele.
- `@app.get("/notas/")`: Quando alguém fizer uma requisição GET para `/notas/`, execute esta função
- `@app.post("/notas/")`: Quando alguém fizer uma requisição POST para `/notas/`, execute esta função
- `@app.put`: Para atualizar
- `@app.delete`: Para deletar

#### 4. **Funções (def)**
```python
def criar_nota(nota: schemas.NotaCreate, db: Session = Depends(get_db)):
    return crud.create_nota(db=db, nota=nota)
```
**O que cada parte significa?**
- `def criar_nota`: Define uma nova função chamada "criar_nota"
- `nota: schemas.NotaCreate`: Recebe um parâmetro chamado "nota" que deve seguir o formato `NotaCreate`
- `db: Session = Depends(get_db)`: Recebe automaticamente uma conexão com o banco de dados
- `return crud.create_nota(...)`: Retorna o resultado de criar a nota no banco

#### 5. **Tipos de Dados**
```python
def obter_nota(nota_id: int, db: Session = Depends(get_db)):
```
- `nota_id: int`: O parâmetro deve ser um número inteiro
- `: List[schemas.Nota]`: A função retorna uma lista de Notas

#### 6. **Tratamento de Erros**
```python
if db_nota is None:
    raise HTTPException(status_code=404, detail="Nota não encontrada")
```
**O que significa?** Se a nota não for encontrada (`None`), retorna um erro 404 com a mensagem "Nota não encontrada".

#### 7. **Injeção de Dependências**
```python
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```
**O que significa?** Esta função abre uma conexão com o banco, a disponibiliza (yield), e depois fecha a conexão.

### Como Funciona uma Requisição?

**Exemplo: Criar uma nota**

1. Cliente envia: `POST /notas/` com dados JSON
2. FastAPI recebe a requisição
3. FastAPI valida os dados usando `schemas.NotaCreate`
4. FastAPI chama a função `criar_nota()`
5. A função usa `get_db()` para abrir conexão com banco
6. A função chama `crud.create_nota()` que salva no banco
7. O banco retorna a nota criada com ID
8. FastAPI converte para JSON e envia de volta ao cliente

### Arquivos Importantes

#### **models.py** - Define a estrutura da tabela
```python
class Nota(Base):
    __tablename__ = "notas"
    id = Column(Integer, primary_key=True)
    nome_aluno = Column(String)
    ...
```
**Pensa assim:** É como desenhar um formulário dizendo quais campos existem.

#### **schemas.py** - Valida os dados
```python
class NotaCreate(BaseModel):
    nome_aluno: str
    disciplina: str
    nota: float
    semestre: str
```
**Pensa assim:** É um "molde" que garante que os dados estejam no formato correto.

#### **crud.py** - Operações no banco
```python
def create_nota(db: Session, nota: schemas.NotaCreate):
    db_nota = models.Nota(**nota.dict())
    db.add(db_nota)
    db.commit()
    return db_nota
```
**O que faz?**
1. Cria um objeto Nota
2. Adiciona ao banco (`db.add`)
3. Salva permanentemente (`db.commit`)
4. Retorna a nota criada

## 🧪 Testando a API

### Usando cURL (Terminal)

**Criar uma nota:**
```bash
curl -X POST "http://localhost:8000/notas/" \
  -H "Content-Type: application/json" \
  -d '{
    "nome_aluno": "Pedro Costa",
    "disciplina": "História",
    "nota": 7.5,
    "semestre": "2025.1"
  }'
```

**Listar todas as notas:**
```bash
curl -X GET "http://localhost:8000/notas/"
```

**Buscar nota específica:**
```bash
curl -X GET "http://localhost:8000/notas/1"
```

**Atualizar nota:**
```bash
curl -X PUT "http://localhost:8000/notas/1" \
  -H "Content-Type: application/json" \
  -d '{
    "nome_aluno": "Pedro Costa",
    "disciplina": "História",
    "nota": 8.5,
    "semestre": "2025.1"
  }'
```

**Deletar nota:**
```bash
curl -X DELETE "http://localhost:8000/notas/1"
```

### Usando Python (requests)

```python
import requests

# Criar nota
nova_nota = {
    "nome_aluno": "Ana Paula",
    "disciplina": "Química",
    "nota": 9.0,
    "semestre": "2025.1"
}
response = requests.post("http://localhost:8000/notas/", json=nova_nota)
print(response.json())

# Listar notas
response = requests.get("http://localhost:8000/notas/")
print(response.json())
```

## 🔧 Migrações do Banco de Dados

### O que são migrações?
Migrações são como um "histórico de versões" do banco de dados. Cada vez que você muda a estrutura (adiciona campo, remove tabela, etc.), cria uma migração.

### Comandos Úteis

**Criar nova migração (após alterar models.py):**
```bash
alembic revision --autogenerate -m "Descrição da mudança"
```

**Aplicar migrações:**
```bash
alembic upgrade head
```

**Ver histórico de migrações:**
```bash
alembic history
```

**Voltar uma migração:**
```bash
alembic downgrade -1
```

## 🎓 Glossário de Termos

- **API**: Interface de Programação de Aplicações - permite que programas conversem entre si
- **REST**: Estilo de arquitetura para APIs que usa métodos HTTP (GET, POST, PUT, DELETE)
- **Endpoint**: Um "caminho" na API (ex: `/notas/`)
- **JSON**: Formato de texto para trocar dados entre programas
- **ORM**: Mapeamento Objeto-Relacional - permite usar Python em vez de SQL
- **SQLite**: Banco de dados leve que salva tudo em um arquivo
- **Schema**: Estrutura/formato dos dados
- **CRUD**: Create (Criar), Read (Ler), Update (Atualizar), Delete (Deletar)
- **Migration**: Mudança na estrutura do banco de dados

## ❓ Problemas Comuns

### Erro: "Address already in use"
**Solução:** Outra instância está rodando. Mate o processo:
```bash
lsof -ti:8000 | xargs kill -9
```

### Erro: "No module named 'fastapi'"
**Solução:** Instale as dependências:
```bash
pip install fastapi uvicorn sqlalchemy alembic
```

### Banco não cria tabelas
**Solução:** Execute as migrações:
```bash
alembic upgrade head
```

## 📚 Recursos para Aprender Mais

- [Documentação FastAPI](https://fastapi.tiangolo.com/)
- [Tutorial Python Básico](https://docs.python.org/pt-br/3/tutorial/)
- [SQLAlchemy Tutorial](https://docs.sqlalchemy.org/en/20/tutorial/)
- [HTTP Methods (GET, POST, etc.)](https://developer.mozilla.org/pt-BR/docs/Web/HTTP/Methods)

## 📄 Licença

Projeto educacional - Livre para uso e modificação.

---

**Desenvolvido com ❤️ usando FastAPI**
