# Python, ambiente virtual, FastAPI e Uvicorn

## Ambiente virtual

O ambiente virtual isola as dependências Python do projeto das dependências instaladas no sistema operacional.

```bash
source .venv/bin/activate
which python
python -m pip --version
```

Após ativar a `.venv`, `python` e `pip` apontam para arquivos dentro do projeto.

## Por que usar `python -m`

```bash
python -m pip install pacote
python -m uvicorn app.main:app --reload
```

`-m` pede ao Python ativo que execute um módulo. Isso reduz o risco de chamar um `pip` ou `uvicorn` global, fora da `.venv`.

## FastAPI e Uvicorn

```text
FastAPI → framework que define rotas e respostas HTTP
Uvicorn → servidor ASGI que recebe requisições HTTP e executa a FastAPI
```

```text
app.main:app
│   │    └── objeto FastAPI chamado app
│   └────── módulo app/main.py
└────────── pacote app
```

## Endpoints importantes

| Endpoint | Objetivo |
| --- | --- |
| `/health` | Liveness básico da API; não consulta PostgreSQL. |
| `/plants` | Lista plantas consultando PostgreSQL. |
| `/plants/{id}` | Retorna uma planta ou `404`. |
| `/metrics` | Expõe métricas no formato Prometheus. |

`/health → 200` não prova que o banco está saudável. A evidência de integração é `/plants` ou um check específico de banco.

## Variáveis de ambiente

FastAPI lê configuração com `os.getenv()`.

```text
DB_HOST=postgres
DB_PORT=5432
DB_NAME=renewable
DB_USER=app_user
DB_PASSWORD_FILE=/run/secrets/db_password
```

No Docker, essas variáveis pertencem ao container da API. O valor da senha não deve ficar no código ou em `environment`; a API recebe apenas o caminho do arquivo secreto.
