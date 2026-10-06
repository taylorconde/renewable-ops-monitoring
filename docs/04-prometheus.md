# Prometheus e métricas

## Conceito

Prometheus coleta métricas por pull: ele faz requisições periódicas aos targets configurados.

```text
Prometheus
→ GET http://api:8000/metrics
→ armazena séries temporais
→ disponibiliza consulta e interface em localhost:9090
```

## Instrumentação da API

O pacote Python `prometheus-client` adiciona a capacidade de expor métricas. Ele é uma dependência da API e entra em `requirements.txt`.

A rota `/metrics` em FastAPI usa `generate_latest()` para produzir texto no formato Prometheus.

## Configuração de scrape

Arquivo: `monitoring/prometheus.yml`.

```yaml
global:
  scrape_interval: 15s
  scrape_timeout: 5s

scrape_configs:
  - job_name: renewable-api
    metrics_path: /metrics
    static_configs:
      - targets:
          - api:8000
```

| Campo | Significado |
| --- | --- |
| `scrape_interval` | Frequência da coleta. |
| `scrape_timeout` | Tempo máximo de espera por coleta. |
| `job_name` | Nome lógico do grupo de targets; vira o label `job`. |
| `metrics_path` | Rota HTTP que expõe métricas. |
| `targets` | Endereços que Prometheus consulta. |

`renewable-api` é um nome escolhido para o job; não é o nome do container. `api:8000` usa o serviço Compose `api` e a porta interna da aplicação.

## Persistência

```yaml
prometheus_data:/prometheus
```

`prometheus_data` é um volume nomeado do Docker. O Prometheus grava seu banco de séries temporais em `/prometheus` dentro do container. O volume persiste mesmo se o container for removido; `docker compose down -v` o remove.

## Próximas métricas

- contador de requisições HTTP por método, rota e status;
- histograma de duração das requisições;
- disponibilidade de plantas e telemetria simulada;
- métricas de falhas de integração com banco.
