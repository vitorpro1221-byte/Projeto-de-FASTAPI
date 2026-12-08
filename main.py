from fastapi import FastAPI, HTTPException
from sqlmodel import SQLModel, Field, create_engine, Session, select
from contextlib import asynccontextmanager
from pydantic import field_validator, ValidationInfo
from fastapi.middleware.cors import CORSMiddleware

sqlite_url = "sqlite:///tarefas.db"
engine = create_engine(sqlite_url)

class Tarefa(SQLModel, table=True):  # a tabela dos modelos de tarefas nao e pra mexer nada aqui e so pra ser um banco de dados basicamente.
    id: int | None = Field(default=None, primary_key=True)
    titulo: str
    descricao: str = ""
    concluida: bool = False

class TarefaCreate(SQLModel):
    titulo: str
    descricao: str = ""
    concluida: bool = False

    @field_validator("titulo", mode="after")
    @classmethod
    def rejeitar_string_vazio(cls, value: str,) -> str:
        if value.strip() == "":
            raise ValueError("Titulo não pode ser vazio")
        return value
    
class TarefaUpdate(SQLModel):
    titulo: str | None = None
    descricao: str | None = None
    concluida: bool | None = None

    @field_validator("titulo", "descricao", "concluida", mode="after")
    @classmethod
    def rejeitar_null(cls, value: str | bool | None, info: ValidationInfo) -> str | bool:
        if value is None:
            raise ValueError(f"{info.field_name} não pode ser nulo")
        if isinstance(value, str) and info.field_name == "titulo" and value.strip() == "":
            raise ValueError(f"{info.field_name} não pode ser vazio")
        return value
    
class TarefaPublic(SQLModel):
    id: int
    titulo: str
    descricao: str
    concluida: bool

@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield
    # Aqui você pode adicionar código para executar quando a aplicação for encerrada, se necessário.

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5500", "http://127.0.0.1:5500"],  # Substitua pelo domínio do seu front-end 
    allow_methods=["GET", "POST", "DELETE", "PATCH"], # importante nunca usa o curinga sempre defina os metodos que quer permitir
    allow_credentials=False,
    allow_headers=["Content-Type", "Authorization"]
)

@app.post("/tarefas", status_code=201, response_model=TarefaPublic)
def criar_tarefa(tarefa_criar: TarefaCreate):
    tarefa_criada = Tarefa(**tarefa_criar.model_dump())
    with Session(engine) as session:
        session.add(tarefa_criada)
        session.commit()
        session.refresh(tarefa_criada)
    return tarefa_criada

@app.get("/tarefas", response_model=list[TarefaPublic])
def listar_tarefas():
    with Session(engine) as session:
        pedido = select(Tarefa)
        resultado = session.exec(pedido)
        todas_tarefas = resultado.all()
    return todas_tarefas

@app.get("/tarefas/{tarefa_id}", response_model=TarefaPublic)
def obter_tarefa(tarefa_id: int):
    with Session(engine) as session:
        tarefa = session.get(Tarefa, tarefa_id)
        if tarefa is None:
            raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefa

@app.patch("/tarefas/{tarefa_id}", response_model=TarefaPublic)
def atualizar_tarefa(tarefa_id: int, tarefa_dados: TarefaUpdate):
    with Session(engine) as session:
        tarefa_do_banco_de_dados = session.get(Tarefa, tarefa_id)
        if tarefa_do_banco_de_dados is None:
            raise HTTPException(status_code=404, detail="Tarefa não encontrada")
        tabela_com_entrada_do_usuario = tarefa_dados.model_dump(exclude_unset=True)
        tarefa_do_banco_de_dados.sqlmodel_update(tabela_com_entrada_do_usuario)
        session.add(tarefa_do_banco_de_dados)
        session.commit()
        session.refresh(tarefa_do_banco_de_dados)
    return tarefa_do_banco_de_dados

@app.delete("/tarefas/{tarefa_id}", status_code=204)
def deletar_tarefa(tarefa_id: int):
    with Session(engine) as session:
        tarefa_deletada = session.get(Tarefa, tarefa_id)
        if tarefa_deletada is None:
            raise HTTPException(status_code=404, detail="Tarefa não encontrada")
        session.delete(tarefa_deletada)
        session.commit()
    return None


