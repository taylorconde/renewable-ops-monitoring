# Renewable Operations Monitoring Lab

[![CI](https://github.com/taylorconde/renewable-ops-monitoring/actions/workflows/ci.yml/badge.svg)](https://github.com/taylorconde/renewable-ops-monitoring/actions/workflows/ci.yml)

Laboratório prático de operação e monitoramento de uma API de usinas de energia renovável: observabilidade, troubleshooting, simulação de falhas e runbooks.

## Arquitetura

```text
curl / cliente ──► FastAPI (api:8000) ──► PostgreSQL (postgres:5432)
                        │
                        └── /metrics ◄── Prometheus (prometheus:9090)
```

| Serviço | Responsabilidade |
| --- | --- |
| `api` | FastAPI + Uvicorn, expõe endpoints de usinas e métricas HTTP |
| `postgres` | Armazena usinas (`db/schema.sql`, `db/seed.sql`) |
| `prometheus` | Coleta `/metrics` da API a cada 15s |

A senha do banco e o token de `/simulate/auth` são injetados via Docker secrets (`DB_PASSWORD_FILE`, `API_TOKEN_FILE`), nunca por variável de ambiente ou código.

## Como rodar

```bash
mkdir -p secrets
openssl rand -hex 16 > secrets/db_password.txt
openssl rand -hex 16 > secrets/api_token.txt
docker compose up -d --build --wait
docker compose exec -T postgres psql -U app_user -d renewable < db/schema.sql
docker compose exec -T postgres psql -U app_user -d renewable < db/seed.sql
curl http://localhost:8000/plants
```

- API: http://localhost:8000
- Prometheus: http://localhost:9090

## Simulação de falhas

| Endpoint | Cenário |
| --- | --- |
| `/simulate/error` | Erro 500 |
| `/simulate/slow` | Latência alta |
| `/simulate/bad-request` | Erro de validação (4xx) |
| `/simulate/auth`, `/simulate/admin` | 401 / 403 |
| `/simulate/calculation-error` | Exceção não tratada |

Use esses endpoints para gerar sinais e investigar pelo Prometheus e pelos logs (`docker compose logs api`).

## Scripts de diagnóstico

- `scripts/check_api.py`: health check HTTP com classificação OK / ALERTA / CRITICO.
- `scripts/check_db.py`: teste de conectividade com o PostgreSQL.

## Documentação

A pasta [`docs/`](docs/README.md) é a base de estudos (também abre como vault no Obsidian):

- [Arquitetura](docs/architecture.md)
- [Runbook: conectividade com PostgreSQL](docs/runbooks/database-connectivity.md)
- [Registro de aprendizado](docs/learning-log.md)

## Próximos passos

Grafana, consultas PromQL, logs com Loki e cenários completos de incidente.
