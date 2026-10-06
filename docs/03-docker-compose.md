# Docker e Docker Compose

## Conceitos

```text
Dockerfile → receita para construir uma imagem
Imagem     → modelo imutável com sistema, dependências e aplicação
Container  → execução concreta de uma imagem
Serviço    → definição lógica no docker-compose.yml que cria um ou mais containers
```

No laboratório:

```text
serviço api        → container renewable-api
serviço postgres   → container renewable-postgres
serviço prometheus → container renewable-prometheus
```

## Dockerfile da API

O Dockerfile:

1. parte de uma imagem Python;
2. copia `requirements.txt`;
3. instala dependências;
4. copia `app/` para `/app/app` dentro da imagem;
5. inicia Uvicorn.

`.dockerignore` impede que `.venv`, `.git` e `secrets/` entrem no contexto de build.

## Comandos essenciais

```bash
docker compose config
docker compose ps
docker compose logs api --tail 30
docker compose up -d api
docker compose up -d --build api
docker compose exec api sh
docker compose exec postgres psql -U app_user -d renewable
```

## Quando usar cada ação

```text
Mudou app.py, Dockerfile ou requirements.txt
→ docker compose up -d --build api

Mudou environment, ports, secrets ou dependências no Compose
→ docker compose up -d api

Mudou apenas arquivo montado, como prometheus.yml
→ reiniciar ou recarregar a aplicação que lê o arquivo
```

`docker compose restart` reinicia o container existente; não aplica alterações de `environment` ou de imagem.

## Rede Docker

Docker Compose cria uma rede padrão do projeto e conecta os serviços nela. O DNS interno resolve nomes de serviços:

```text
api       → container da API
postgres  → container do PostgreSQL
prometheus → container do Prometheus
```

Por isso a API usa `DB_HOST=postgres`, e não um IP interno que pode mudar quando o container é recriado.
