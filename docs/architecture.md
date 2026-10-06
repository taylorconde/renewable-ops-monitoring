# Arquitetura atual

## Fluxo principal

```text
Cliente ou curl no Linux
        │
        ▼
localhost:8000
        │ porta publicada pelo Docker
        ▼
Serviço Compose: api
Container: renewable-api
Python → Uvicorn → FastAPI
        │ DB_HOST=postgres
        ▼
DNS interno do Docker
        │
        ▼
Serviço Compose: postgres
Container: renewable-postgres
PostgreSQL:5432
```

## Observabilidade

```text
FastAPI /metrics
        │
        ▼
Serviço Compose: prometheus
Container: renewable-prometheus
        │
        ▼
localhost:9090
```

Prometheus usa `api:8000` como target. `api` é o nome do serviço no Docker Compose, resolvido pelo DNS interno da rede do projeto.

## Serviços atuais

| Serviço Compose | Container | Responsabilidade |
| --- | --- | --- |
| `api` | `renewable-api` | Executa Python, Uvicorn e FastAPI. |
| `postgres` | `renewable-postgres` | Armazena plantas e responde SQL. |
| `prometheus` | `renewable-prometheus` | Coleta e armazena métricas. |

## Persistência e configuração

| Recurso | Localização | Finalidade |
| --- | --- | --- |
| `postgres_data` | Volume nomeado Docker | Dados do PostgreSQL. |
| `prometheus_data` | Volume nomeado Docker | Séries temporais do Prometheus. |
| `monitoring/prometheus.yml` | Arquivo do projeto montado no container | Configuração de scrape. |
| `secrets/db_password.txt` | Arquivo local ignorado pelo Git | Senha do laboratório. |

Os volumes nomeados são gerenciados pelo Docker e sobrevivem à remoção de containers. `docker compose down -v` remove também os volumes e seus dados.
