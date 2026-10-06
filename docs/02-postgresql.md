# PostgreSQL e SQL básico

## Modelo inicial

Tabela `plants`:

| Coluna | Tipo | Uso |
| --- | --- | --- |
| `id` | `INTEGER` com identidade | Identificador único. |
| `name` | `VARCHAR(100)` | Nome da planta. |
| `plant_type` | `VARCHAR(20)` | Tipo de geração, como solar ou eólica. |
| `status` | `VARCHAR(20)` | Estado operacional. |
| `power_mw` | `NUMERIC(10,2)` | Potência em MW. |

`NUMERIC` foi escolhido para evitar imprecisão de ponto flutuante em dados numéricos.

## Acesso no laboratório

```bash
docker compose exec -it postgres psql -U app_user -d renewable
```

`psql` é um cliente PostgreSQL. Ele não é o banco; é uma ferramenta que envia SQL ao servidor PostgreSQL.

Comandos úteis do `psql`:

```text
\dt        lista tabelas do schema atual
\d plants  descreve a tabela plants
\q         sai do psql
```

## Consultas praticadas

```sql
SELECT * FROM plants;

SELECT name, status, power_mw
FROM plants
WHERE status = 'maintenance';

SELECT name, plant_type, power_mw
FROM plants
WHERE status = 'online'
ORDER BY power_mw DESC;

SELECT status, COUNT(*) AS total_plants
FROM plants
GROUP BY status;

SELECT SUM(power_mw) AS total_online_mw
FROM plants
WHERE status = 'online';
```

## FastAPI e PostgreSQL

O driver `psycopg` conecta a API ao banco. `dict_row` converte linhas SQL em dicionários Python, que a FastAPI pode serializar como JSON.

```text
plant_type AS type
```

é um alias SQL: a coluna continua `plant_type` na tabela, mas a resposta da consulta usa `type` como nome de campo.
