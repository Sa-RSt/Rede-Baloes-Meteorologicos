# interface-web

Interface web Flask + SQLAlchemy para a rede de balões meteorológicos. Ela lê
as tabelas `Baloes` e `Leituras` de `sqlite.db` e expõe uma página de tabela
por par balão/sensor:

```
/                     # todos os balões, exibidos como cartões responsivos
/<balao_id>           # todos os tipos de sensor de um balão, exibidos como cartões
/<balao_id>/<sensor>  # leituras de um sensor, ordenadas por data_hora
```

As leituras são sempre ordenadas por `data_hora` em ordem decrescente (mais
recentes primeiro).

## Banco de dados

A aplicação espera este esquema SQLite:

```sql
CREATE TABLE IF NOT EXISTS Baloes (
    id INTEGER PRIMARY KEY,
    nome VARCHAR(50) NOT NULL,
    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS Leituras (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    balao_id INTEGER NOT NULL,
    sensor VARCHAR(50) NOT NULL,
    leitura NUMERIC NOT NULL,
    data_hora DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (balao_id) REFERENCES Baloes(id)
);

CREATE INDEX IF NOT EXISTS idx_leituras_balao ON Leituras(balao_id);
CREATE INDEX IF NOT EXISTS idx_leituras_data ON Leituras(data_hora);
```

Por padrão, o arquivo do banco de dados é `sqlite.db` ao lado de
`pyproject.toml`. Defina `DATABASE_URL` para usar um banco de dados diferente,
por exemplo:

```sh
DATABASE_URL=sqlite:////absolute/path/to/sqlite.db uv run interface-web
```

Se o arquivo ou as tabelas não existirem, eles são criados automaticamente na
inicialização. Também podem ser criados explicitamente com:

```sh
uv run flask --app interface_web init-db
```

## Gerando dados de teste aleatórios

O script `seed-db` cria um novo banco de dados populado com balões e leituras
aleatórios para cada tipo de sensor. Por padrão, ele grava `sqlite.db` ao lado
de `pyproject.toml`:

```sh
uv run seed-db --force
```

Opções:

```text
--database PATH      arquivo SQLite de saída (padrão: ./sqlite.db)
--baloes N           número de balões, IDs 1..N (padrão: 4)
--readings N         leituras por par balão/sensor (padrão: 100)
--days N             intervalo de tempo coberto pelas leituras (padrão: 7)
--seed N             semente aleatória para dados reproduzíveis
--force              sobrescreve o banco de dados se ele já existir
```

`--stations` é aceito como alias retrocompatível de `--baloes`.

Exemplo com dois balões e 50 leituras por par:

```sh
uv run seed-db --force --baloes 2 --readings 50 --days 3 --seed 42
```

## Executando

```sh
uv run interface-web
```

Depois, abra <http://127.0.0.1:5000/>. A página inicial lista cada balão como
um cartão; selecione um balão para ver seus tipos de sensor como cartões.

Variáveis de ambiente:

- `DATABASE_URL` — URL do banco de dados do SQLAlchemy (padrão: o `sqlite.db` local).
- `HOST` — endereço de bind (padrão: `127.0.0.1`).
- `PORT` — porta HTTP (padrão: `5000`).
- `FLASK_DEBUG=1` — habilita o depurador do Flask.

## Interface (UI)

A interface usa Bootstrap 5 e jQuery. O cabeçalho contém:

- um menu em árvore de todos os balões (expansível) com seus tipos de sensor
  como folhas;
- links de cada balão para sua página de cartões;
- links rápidos para todos os tipos de sensor do balão exibido no momento.

A página inicial mostra todos os balões em uma linha responsiva de cartões.
Cada página de balão mostra os tipos de sensor daquele balão no mesmo layout
de cartões. A tabela de leituras mostra data/hora, leitura, sensor e balão para
cada linha.

## Testes

```sh
uv run pytest
```

Os testes usam bancos de dados SQLite temporários e isolados e cobrem o esquema
e os índices, a ordenação por timestamp, todas as páginas de balão/sensor, a
navegação em árvore/atalhos, nomes de sensores com Unicode e as páginas 404.
