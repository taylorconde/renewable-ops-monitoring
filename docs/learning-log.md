# Registro de aprendizado

## Fundamentos praticados

- Ambiente virtual Python, `pip`, `requirements.txt` e `python -m`.
- FastAPI, Uvicorn, rotas e códigos HTTP.
- Diferença entre `404`, `500`, timeout e connection refused.
- PostgreSQL básico: tabelas, `SELECT`, `WHERE`, `ORDER BY`, `COUNT`, `GROUP BY` e `SUM`.
- Docker: imagens, containers, volumes, redes, serviços Compose e secrets por arquivo.
- Prometheus: endpoint `/metrics`, scrape, target, job e persistência.

## Incidentes praticados

| Cenário | Evidência principal | Conclusão |
| --- | --- | --- |
| PostgreSQL parado | `connection refused` e container indisponível | API acessível, dependência PostgreSQL parada. |
| Senha incorreta | `password authentication failed` | Banco alcançável, falha de credencial/configuração. |
| Hostname incorreto | `Temporary failure in name resolution` | API não resolveu o serviço PostgreSQL no DNS Docker. |

## Método de troubleshooting

```text
ALERTA
→ TRIAGEM
→ IMPACTO
→ EVIDÊNCIAS
→ LOGS
→ HIPÓTESE/CAUSA
→ AÇÃO/MITIGAÇÃO
→ VALIDAÇÃO
→ DOCUMENTAÇÃO/ESCALONAMENTO
```

## Próximos objetivos

1. Criar métricas HTTP personalizadas.
2. Consultar métricas com PromQL.
3. Adicionar Grafana e dashboard operacional.
4. Centralizar logs com Loki.
5. Simular telemetria, anomalias e incidentes completos.
