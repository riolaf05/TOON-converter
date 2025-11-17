# TOON Query Library

Una libreria Python che consente di eseguire query su database SQL e MongoDB, restituendo automaticamente i risultati nel formato **TOON** (Token-Oriented Object Notation).

## Cos'è TOON?

TOON è un formato di serializzazione compatto e leggibile, progettato specificamente per ridurre l'uso di token quando si passa dati strutturati a modelli di linguaggio di grandi dimensioni (LLM). Questo formato è particolarmente vantaggioso quando si lavora con API di LLM che addebitano in base al numero di token utilizzati.

Per maggiori informazioni su TOON e perché è importante, consulta:
- **[TOON: Why It Matters More Than You Think](https://medium.com/@frulouis/toon-why-it-matters-more-than-you-think-0480f8538d0a)** - Articolo approfondito su Medium che spiega l'importanza del formato TOON

## Caratteristiche

- ✅ **Query SQL**: Supporto completo per database SQL tramite SQLAlchemy
- ✅ **Query MongoDB**: Supporto completo per MongoDB tramite PyMongo
- ✅ **Conversione automatica**: I risultati vengono automaticamente convertiti in formato TOON
- ✅ **Formato compatto**: Riduzione significativa dei token rispetto a JSON standard
- ✅ **Facile da usare**: API semplice e intuitiva
- ✅ **Flessibile**: Supporta query parametrizzate e proiezioni

## Installazione

### Requisiti

- Python 3.7 o superiore

### Installazione delle dipendenze

```bash
pip install -r requirements.txt
```

Oppure installa direttamente le dipendenze:

```bash
pip install sqlalchemy>=2.0.0 pymongo>=4.0.0
```

### Installazione come pacchetto

```bash
pip install -e .
```

## Utilizzo

### Query SQL

#### Esempio base

```python
from toon_query import query_sql

# Connessione a un database SQLite
connection_string = "sqlite:///example.db"
query = "SELECT * FROM users WHERE age > 30"

# Esegui la query e ottieni il risultato in formato TOON
result = query_sql(connection_string, query)
print(result)
```

#### Query parametrizzate

```python
from toon_query import query_sql

connection_string = "postgresql://user:password@localhost/mydb"
query = "SELECT * FROM users WHERE age > :age AND city = :city"
params = {"age": 30, "city": "Rome"}

result = query_sql(connection_string, query, params=params)
print(result)
```

#### Ottenere risultati come dizionari Python

```python
from toon_query import query_sql

connection_string = "sqlite:///example.db"
query = "SELECT * FROM users"

# Restituisce lista di dizionari invece di stringa TOON
results = query_sql(connection_string, query, return_toon=False)
for row in results:
    print(row)
```

#### Usando un engine SQLAlchemy esistente

```python
from sqlalchemy import create_engine
from toon_query import execute_sql

engine = create_engine("postgresql://user:password@localhost/mydb")
query = "SELECT name, email FROM users"

result = execute_sql(engine, query)
print(result)
```

### Query MongoDB

#### Esempio base

```python
from toon_query import query_mongodb

connection_string = "mongodb://localhost:27017/"
database_name = "mydb"
collection_name = "users"

# Query semplice: tutti i documenti
result = query_mongodb(connection_string, database_name, collection_name)
print(result)
```

#### Query con filtro

```python
from toon_query import query_mongodb

connection_string = "mongodb://localhost:27017/"
database_name = "mydb"
collection_name = "users"

# Query con filtro
query = {"age": {"$gt": 30}, "city": "Rome"}
result = query_mongodb(connection_string, database_name, collection_name, query=query)
print(result)
```

#### Query con proiezione e limite

```python
from toon_query import query_mongodb

connection_string = "mongodb://localhost:27017/"
database_name = "mydb"
collection_name = "users"

query = {"age": {"$gt": 30}}
projection = {"name": 1, "email": 1, "_id": 0}  # Solo name e email
limit = 10  # Massimo 10 risultati

result = query_mongodb(
    connection_string,
    database_name,
    collection_name,
    query=query,
    projection=projection,
    limit=limit
)
print(result)
```

#### Usando una collezione MongoDB esistente

```python
from pymongo import MongoClient
from toon_query import execute_mongo

client = MongoClient("mongodb://localhost:27017/")
db = client["mydb"]
collection = db["users"]

query = {"age": {"$gt": 30}}
result = execute_mongo(collection, query=query)
print(result)
```

### Conversione manuale in TOON

Puoi anche convertire manualmente qualsiasi struttura dati Python in formato TOON:

```python
from toon_query import to_toon

# Lista di dizionari
data = [
    {"name": "Alice", "age": 30, "city": "Rome"},
    {"name": "Bob", "age": 25, "city": "Milan"},
    {"name": "Charlie", "age": 35, "city": "Naples"}
]

toon_output = to_toon(data)
print(toon_output)
```

Output:
```
data[3]{name,age,city}:
  "Alice",30,"Rome"
  "Bob",25,"Milan"
  "Charlie",35,"Naples"
```

## Formato TOON

Il formato TOON è progettato per essere compatto e leggibile. Ecco alcuni esempi:

### Lista di oggetti con stessa struttura

```python
data = [
    {"id": 1, "name": "Alice", "age": 30},
    {"id": 2, "name": "Bob", "age": 25}
]
```

Output TOON:
```
data[2]{id,name,age}:
  1,"Alice",30
  2,"Bob",25
```

### Oggetti singoli

```python
data = {"name": "Alice", "age": 30, "city": "Rome"}
```

Output TOON:
```
{name:"Alice",age:30,city:"Rome"}
```

### Strutture annidate

```python
data = {
    "user": {"name": "Alice", "age": 30},
    "address": {"street": "Via Roma", "number": 10}
}
```

Output TOON:
```
{user:{name:"Alice",age:30},address:{street:"Via Roma",number:10}}
```

## Stringhe di connessione

### SQL

La libreria supporta tutte le stringhe di connessione supportate da SQLAlchemy:

- **SQLite**: `sqlite:///path/to/database.db`
- **PostgreSQL**: `postgresql://user:password@host:port/database`
- **MySQL**: `mysql://user:password@host:port/database`
- **SQL Server**: `mssql+pyodbc://user:password@host:port/database?driver=ODBC+Driver+17+for+SQL+Server`
- E molti altri...

### MongoDB

- **Locale**: `mongodb://localhost:27017/`
- **Con autenticazione**: `mongodb://username:password@host:port/`
- **Replica Set**: `mongodb://host1:port1,host2:port2/?replicaSet=rs0`
- **Atlas**: `mongodb+srv://username:password@cluster.mongodb.net/`

## API Reference

### `query_sql(connection_string, query, params=None, return_toon=True)`

Esegue una query SQL e restituisce i risultati in formato TOON.

**Parametri:**
- `connection_string` (str): Stringa di connessione SQLAlchemy
- `query` (str): Query SQL da eseguire
- `params` (dict, optional): Parametri per query parametrizzate
- `return_toon` (bool): Se True restituisce stringa TOON, altrimenti lista di dict

**Ritorna:** Stringa TOON o lista di dizionari

### `execute_sql(engine, query, params=None, return_toon=True)`

Esegue una query SQL usando un engine SQLAlchemy esistente.

**Parametri:**
- `engine` (Engine): Engine SQLAlchemy
- `query` (str): Query SQL da eseguire
- `params` (dict, optional): Parametri per query parametrizzate
- `return_toon` (bool): Se True restituisce stringa TOON, altrimenti lista di dict

**Ritorna:** Stringa TOON o lista di dizionari

### `query_mongodb(connection_string, database_name, collection_name, query=None, projection=None, limit=None, return_toon=True)`

Esegue una query MongoDB e restituisce i risultati in formato TOON.

**Parametri:**
- `connection_string` (str): Stringa di connessione MongoDB
- `database_name` (str): Nome del database
- `collection_name` (str): Nome della collezione
- `query` (dict, optional): Filtro MongoDB (default: {})
- `projection` (dict, optional): Proiezione per selezionare campi
- `limit` (int, optional): Limite di documenti da restituire
- `return_toon` (bool): Se True restituisce stringa TOON, altrimenti lista di dict

**Ritorna:** Stringa TOON o lista di dizionari

### `execute_mongo(collection, query=None, projection=None, limit=None, return_toon=True)`

Esegue una query MongoDB usando una collezione esistente.

**Parametri:**
- `collection` (Collection): Collezione MongoDB
- `query` (dict, optional): Filtro MongoDB (default: {})
- `projection` (dict, optional): Proiezione per selezionare campi
- `limit` (int, optional): Limite di documenti da restituire
- `return_toon` (bool): Se True restituisce stringa TOON, altrimenti lista di dict

**Ritorna:** Stringa TOON o lista di dizionari

### `to_toon(data)`

Converte qualsiasi struttura dati Python in formato TOON.

**Parametri:**
- `data`: Dati da convertire (lista, dizionario o valore primitivo)

**Ritorna:** Stringa in formato TOON

### `dict_to_toon(data)`

Alias di `to_toon()` per compatibilità con API precedenti.

## Esempi completi

### Esempio: Analisi dati utenti da SQL

```python
from toon_query import query_sql

# Connessione al database
connection_string = "postgresql://user:password@localhost/mydb"

# Query per ottenere utenti attivi
query = """
    SELECT 
        id,
        name,
        email,
        created_at,
        last_login
    FROM users
    WHERE active = true
    ORDER BY last_login DESC
    LIMIT 100
"""

# Ottieni risultati in formato TOON
result = query_sql(connection_string, query)
print(result)

# Ora puoi passare 'result' direttamente a un LLM
# con un numero significativamente ridotto di token rispetto a JSON
```

### Esempio: Analisi dati prodotti da MongoDB

```python
from toon_query import query_mongodb

# Connessione a MongoDB
connection_string = "mongodb://localhost:27017/"
database_name = "ecommerce"
collection_name = "products"

# Query per prodotti con alta valutazione
query = {
    "rating": {"$gte": 4.5},
    "stock": {"$gt": 0}
}

# Proiezione: solo campi rilevanti
projection = {
    "name": 1,
    "price": 1,
    "rating": 1,
    "category": 1,
    "_id": 0
}

# Limite a 50 risultati
result = query_mongodb(
    connection_string,
    database_name,
    collection_name,
    query=query,
    projection=projection,
    limit=50
)

print(result)
```

## Vantaggi del formato TOON

1. **Riduzione dei token**: Il formato TOON può ridurre significativamente il numero di token rispetto a JSON standard, specialmente per liste di oggetti con struttura simile.

2. **Leggibilità**: Nonostante la compattezza, il formato rimane leggibile e comprensibile.

3. **Ottimizzato per LLM**: Progettato specificamente per l'uso con modelli di linguaggio di grandi dimensioni.

4. **Efficienza**: Meno token significa costi inferiori quando si utilizzano API a pagamento basate su token.

## Riferimenti e risorse

- **[TOON: Why It Matters More Than You Think](https://medium.com/@frulouis/toon-why-it-matters-more-than-you-think-0480f8538d0a)** - Articolo approfondito su Medium che spiega l'importanza e i vantaggi del formato TOON
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/) - Documentazione ufficiale di SQLAlchemy
- [PyMongo Documentation](https://pymongo.readthedocs.io/) - Documentazione ufficiale di PyMongo
- [TOON Format Specification](https://github.com/toon-format/spec) - Specifica ufficiale del formato TOON (se disponibile)

## Contribuire

I contributi sono benvenuti! Sentiti libero di aprire issue o pull request.

## Licenza

Questo progetto è rilasciato sotto licenza MIT.

## Supporto

Per domande, problemi o suggerimenti, apri una issue su GitHub.

---

**Nota**: Questa libreria è stata creata per semplificare l'integrazione tra database e modelli LLM, riducendo i costi associati all'uso di token. Il formato TOON è particolarmente utile quando si lavora con grandi volumi di dati strutturati che devono essere passati a modelli di linguaggio.
