# Renewable Operations Monitoring Lab — Base de Estudos

Esta pasta é a documentação viva do laboratório. Ela pode ser aberta como um vault no Obsidian e também é versionada junto com o código no Git.

## Como usar no Obsidian

Abra esta pasta como vault:

```text
/home/aragorn/Projects/renewable-ops-monitoring/docs
```

Os documentos usam Markdown comum para continuarem legíveis no GitHub, terminal e qualquer editor.

## Índice

- [Arquitetura atual](architecture.md)
- [Python, ambiente virtual, FastAPI e Uvicorn](01-python-fastapi.md)
- [PostgreSQL e SQL básico](02-postgresql.md)
- [Docker e Docker Compose](03-docker-compose.md)
- [Prometheus e métricas](04-prometheus.md)
- [Registro de aprendizado](learning-log.md)
- [Runbook de conectividade com PostgreSQL](runbooks/database-connectivity.md)
- [Preparação para entrevista](interview/operations-monitoring.md)

## Estado atual

```text
FastAPI em container
→ PostgreSQL em container
→ endpoint /metrics
→ Prometheus em container coletando métricas
```

Próximas etapas: métricas HTTP personalizadas, consultas PromQL, Grafana, logs com Loki e incidentes completos de operações.
