# 📝 To-Do API

API REST para gerenciamento de tarefas, construída com **FastAPI** e **SQLModel**, usando **SQLite** como banco de dados.

## ✨ Funcionalidades

- CRUD completo de tarefas (criar, listar, consultar, atualizar parcialmente e deletar)
- Validação de dados com Pydantic:
  - o título não pode ser vazio, nem só espaços
  - na atualização (`PATCH`), nenhum campo pode ser `null`
- Modelos separados para entrada (`TarefaCreate`, `TarefaUpdate`) e saída (`TarefaPublic`)
- Tabelas criadas automaticamente ao iniciar a aplicação
- Documentação interativa gerada automaticamente (Swagger UI)

## 🛠️ Tecnologias

- Python 3.10+
- [FastAPI](https://fastapi.tiangolo.com/)
- [SQLModel](https://sqlmodel.tiangolo.com/)
- SQLite
- [Uvicorn](https://www.uvicorn.org/)

## 🚀 Como rodar

```bash
# 1. Clone o repositório e entre na pasta do projeto

# 2. Crie e ative um ambiente virtual
python -m venv venv
source venv/bin/activate        # Linux/macOS
venv\Scripts\activate           # Windows

# 3. Instale as dependências
pip install fastapi sqlmodel uvicorn

# 4. Inicie o servidor
uvicorn main:app --reload
```

A API ficará disponível em `http://127.0.0.1:8000`.
A documentação interativa fica em `http://127.0.0.1:8000/docs`.

O arquivo `tarefas.db` é criado automaticamente na primeira execução.

## 📌 Endpoints

| Método | Rota | Descrição | Sucesso | Erros |
|--------|------|-----------|---------|-------|
| POST | `/tarefas` | Cria uma tarefa | 201 | 422 |
| GET | `/tarefas` | Lista todas as tarefas | 200 | — |
| GET | `/tarefas/{tarefa_id}` | Busca uma tarefa pelo ID | 200 | 404 |
| PATCH | `/tarefas/{tarefa_id}` | Atualiza um ou mais campos | 200 | 404, 422 |
| DELETE | `/tarefas/{tarefa_id}` | Remove uma tarefa | 204 | 404 |

## 📦 Modelo de dados

| Campo | Tipo | Obrigatório | Padrão | Observação |
|-------|------|-------------|--------|------------|
| `id` | int | — | — | Gerado automaticamente |
| `titulo` | str | Sim | — | Não pode ser vazio |
| `descricao` | str | Não | `""` | |
| `concluida` | bool | Não | `false` | |

## 🧪 Exemplos de uso

**Criar uma tarefa**

```bash
curl -X POST http://127.0.0.1:8000/tarefas \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Estudar FastAPI", "descricao": "Ler a documentação oficial"}'
```

Resposta (`201`):

```json
{
  "id": 1,
  "titulo": "Estudar FastAPI",
  "descricao": "Ler a documentação oficial",
  "concluida": false
}
```

**Listar tarefas**

```bash
curl http://127.0.0.1:8000/tarefas
```

**Marcar como concluída**

```bash
curl -X PATCH http://127.0.0.1:8000/tarefas/1 \
  -H "Content-Type: application/json" \
  -d '{"concluida": true}'
```

**Deletar uma tarefa**

```bash
curl -X DELETE http://127.0.0.1:8000/tarefas/1
```

**Erro de validação (título vazio)**

```bash
curl -X POST http://127.0.0.1:8000/tarefas \
  -H "Content-Type: application/json" \
  -d '{"titulo": "   "}'
# → 422 Unprocessable Entity
```

**Tarefa inexistente**

```bash
curl http://127.0.0.1:8000/tarefas/999
# → 404 {"detail": "Tarefa não encontrada"}
```

## 🗂️ Estrutura do projeto

```
.
├── main.py
├── tarefas.db      # gerado automaticamente
└── README.md
```

## 🔮 Próximos passos

- [ ] Testes automatizados com pytest
- [ ] Paginação e filtros na listagem
- [ ] Relacionamento entre tabelas
- [ ] Dockerização
