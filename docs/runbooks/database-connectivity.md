# Runbook: Falha de conectividade da API com PostgreSQL

## Sintoma

- `/health` retorna `200`.
- `/plants` retorna `500`.
- O log da API indica falha durante a consulta ao banco de dados.

## Impacto

- Consulta de dados e status das plantas indisponível pela API.
- Dashboards, alertas ou integrações que dependam de `/plants` podem apresentar dados ausentes ou desatualizados.

## Triagem inicial

1. Confirmar o sintoma e o impacto:

   ```bash
   curl -i http://127.0.0.1:8000/health
   curl -i http://127.0.0.1:8000/plants
   ```

2. Verificar o estado dos serviços:

   ```bash
   docker compose ps
   ```

3. Consultar o log do componente que falhou:

   ```bash
   docker compose logs api --tail 30 --timestamps
   ```

4. Consultar o PostgreSQL para confirmar se a tentativa chegou ao banco:

   ```bash
   docker compose logs postgres --tail 30 --timestamps
   ```

5. Se houver falha de resolução de nome, comparar `DB_HOST` da API com o nome do serviço do banco definido em `docker-compose.yml`.

   No laboratório:

   ```yaml
   DB_HOST: postgres
   ```

   deve corresponder a:

   ```yaml
   services:
     postgres:
   ```

## Diagnósticos possíveis

### Connection refused

**Evidência nos logs**

```text
connection refused
```

**Causa provável**

O PostgreSQL está parado, reiniciando, não escuta na porta configurada ou a porta está incorreta.

**Primeira ação segura**

Verificar o estado do serviço:

```bash
docker compose ps
```

Se o PostgreSQL estiver parado, iniciar somente o serviço afetado:

```bash
docker compose start postgres
```

### Password authentication failed

**Evidência nos logs**

```text
FATAL: password authentication failed for user "app_user"
```

**O que esse erro confirma**

A API conseguiu localizar e alcançar o PostgreSQL, mas a autenticação foi rejeitada.

**Causas prováveis**

- `DB_USER` incorreto;
- caminho ou montagem incorreta de `DB_PASSWORD_FILE`;
- secret desatualizado, rotacionado ou diferente do configurado para o usuário;
- API não foi recriada após uma mudança de configuração.

**Primeira ação segura**

Verificar referências e caminhos de configuração, sem exibir valores de secrets:

```bash
docker compose ps
docker compose logs api --tail 30 --timestamps
docker compose config
```

Depois de confirmar a configuração correta, recriar somente a API:

```bash
docker compose up -d api
```

> Alterar `POSTGRES_PASSWORD_FILE` em um banco que já possui volume de dados não altera automaticamente a senha do usuário. A rotação de senha deve seguir procedimento aprovado.

### Falha de DNS/hostname

**Evidência nos logs**

```text
failed to resolve host 'postgres-invalid'
Temporary failure in name resolution
```

**O que esse erro confirma**

A API não conseguiu resolver o nome configurado em `DB_HOST`. A tentativa de conexão não chegou ao PostgreSQL.

**Causas prováveis**

- nome incorreto em `DB_HOST`;
- serviço PostgreSQL com nome diferente do esperado;
- API e PostgreSQL não estão conectados à mesma rede Docker.

**Primeira ação segura**

Comparar `DB_HOST` da API com o nome do serviço PostgreSQL no Compose e verificar o estado dos serviços:

```bash
docker compose config
docker compose ps
```

Depois de corrigir a configuração, recriar somente a API:

```bash
docker compose up -d api
```

## Mitigação

- Aplicar a correção que corresponda à evidência coletada.
- Limitar a mudança ao serviço afetado sempre que possível.
- Não alterar senhas, volumes ou dados sem confirmar a causa e seguir o procedimento aprovado.

## Validação

1. Confirmar que os serviços necessários estão em execução:

   ```bash
   docker compose ps
   ```

2. Confirmar que a API voltou a consultar as plantas:

   ```bash
   curl -i http://127.0.0.1:8000/plants
   ```

3. Registrar horário da recuperação, evidências, causa, ação executada e resultado no ticket ou handover.

## Escalonamento

Escalar para N2, Engenharia ou Infraestrutura quando:

- não houver permissão para acessar logs, configuração ou secret;
- a causa não for identificada após a triagem;
- a correção exigir rotação de senha, alteração de dados ou mudança de infraestrutura;
- o PostgreSQL permanecer indisponível ou em restart loop;
- houver impacto em clientes, telemetria, dados ou SLAs definidos pela operação.
