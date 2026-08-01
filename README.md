# Python for Pros

Repositório de acompanhamento do curso [Python for Pros](https://python-pros.netlify.app/).

Contém os exercícios de cada capítulo do curso e o **Release Tracker**, uma API FastAPI para
rastrear projetos e tarefas, construída progressivamente ao longo das aulas de camada de dados,
middleware, autenticação e deploy.

## Requisitos

- Python 3.14
- [uv](https://docs.astral.sh/uv/) para gerenciamento de dependências
- Docker (para subir o banco Postgres via `compose.yaml`)

## Setup

```bash
uv sync
```

## Banco de dados

O projeto usa Postgres via Docker Compose e Alembic para migrações.

```bash
docker compose up -d          # sobe o banco Postgres
uv run alembic upgrade head   # aplica as migrações
uv run python scripts/seed.py # (opcional) popula com dados de exemplo
```

A connection string padrão é configurada em `src/release_tracker/config.py` e pode ser
sobrescrita com a variável de ambiente `DATABASE_URL` (ou um arquivo `.env`).

## Rodando a API

```bash
uv run fastapi dev src/release_tracker/main.py
```

A documentação interativa fica disponível em `/docs`.

### Endpoints principais

| Método | Rota              | Descrição                  |
| ------ | ----------------- | --------------------------- |
| GET    | `/projects`       | Lista todos os projetos     |
| GET    | `/projects/{id}`  | Busca um projeto por id     |
| POST   | `/projects`       | Cria um projeto             |
| PATCH  | `/projects/{id}`  | Atualiza um projeto         |
| DELETE | `/projects/{id}`  | Remove um projeto           |

## Testes

```bash
uv run pytest
```

## Lint e type checking

```bash
uv run ruff check .
uv run mypy .
```

## Estrutura do repositório

```
main.py                   # exercícios soltos do curso (dataclasses, StrEnum, etc.)
schemas.py                 # exercícios de validação com Pydantic
slugify.py                  # exercício de slugificação
slug/                        # pacote de slugificação
src/release_tracker/         # código da aplicação FastAPI
  ├── main.py                # rotas da API
  ├── models.py               # modelos SQLModel/Pydantic
  ├── database.py              # engine e sessão do banco
  └── config.py                 # configurações via variáveis de ambiente
scripts/seed.py                # script para popular o banco com dados de exemplo
alembic/                        # migrações do banco de dados
tests/                            # testes automatizados (pytest)
```
