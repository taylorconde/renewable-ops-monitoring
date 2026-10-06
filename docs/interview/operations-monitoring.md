# Preparação para entrevista: Operações e Monitoramento

## Narrativa do laboratório

> Construí um laboratório de monitoramento para plantas renováveis com FastAPI, PostgreSQL, Docker Compose e Prometheus. Nele, pratiquei consultas SQL, exposição de métricas, análise de logs, containers, redes Docker e troubleshooting de falhas de disponibilidade, DNS e autenticação.

## Pontos técnicos praticados

- HTTP e APIs REST: `200`, `404`, `500`, timeout e connection refused.
- Diferenciar liveness da aplicação e disponibilidade de dependências.
- PostgreSQL básico e investigação de falhas de conexão.
- Docker Compose, imagens, containers, redes, volumes e secrets.
- Prometheus como coletor de métricas em modelo pull.
- Runbooks, handover e documentação orientada a evidências.

## Uso responsável de IA generativa

> Uso IA como apoio para estruturar hipóteses, sintetizar evidências e criar rascunhos de runbooks. Antes de agir, valido comandos e hipóteses no ambiente e não compartilho senhas, tokens, dados de clientes ou outras informações sensíveis.

## Perguntas para praticar

1. O que você verifica quando `/health` retorna 200 e `/plants` retorna 500?
2. Qual a diferença entre connection refused, timeout e password authentication failed?
3. Por que uma aplicação em Docker Compose usa `DB_HOST=postgres` em vez de `127.0.0.1`?
4. O que é um runbook e quando ele deve ser atualizado?
5. How would you investigate an API endpoint returning HTTP 500 while its health check remains healthy?
