"""
Esempi di utilizzo della libreria TOON Query.
"""

from toon_query import query_sql, query_mongodb, to_toon

# ============================================================================
# Esempio 1: Query SQL base
# ============================================================================

def example_sql_basic():
    """Esempio di query SQL base."""
    print("=" * 60)
    print("Esempio 1: Query SQL base")
    print("=" * 60)
    
    # Nota: Questo esempio richiede un database SQLite esistente
    # Per testare, crea prima un database con una tabella 'users'
    connection_string = "sqlite:///example.db"
    query = "SELECT * FROM users LIMIT 5"
    
    try:
        result = query_sql(connection_string, query)
        print(result)
    except Exception as e:
        print(f"Errore: {e}")
        print("Nota: Assicurati di avere un database SQLite con una tabella 'users'")
    
    print("\n")


# ============================================================================
# Esempio 2: Query SQL parametrizzata
# ============================================================================

def example_sql_parametrized():
    """Esempio di query SQL parametrizzata."""
    print("=" * 60)
    print("Esempio 2: Query SQL parametrizzata")
    print("=" * 60)
    
    connection_string = "sqlite:///example.db"
    query = "SELECT * FROM users WHERE age > :age AND city = :city"
    params = {"age": 30, "city": "Rome"}
    
    try:
        result = query_sql(connection_string, query, params=params)
        print(result)
    except Exception as e:
        print(f"Errore: {e}")
    
    print("\n")


# ============================================================================
# Esempio 3: Query MongoDB base
# ============================================================================

def example_mongodb_basic():
    """Esempio di query MongoDB base."""
    print("=" * 60)
    print("Esempio 3: Query MongoDB base")
    print("=" * 60)
    
    connection_string = "mongodb://localhost:27017/"
    database_name = "testdb"
    collection_name = "users"
    
    try:
        result = query_mongodb(connection_string, database_name, collection_name)
        print(result)
    except Exception as e:
        print(f"Errore: {e}")
        print("Nota: Assicurati di avere MongoDB in esecuzione")
    
    print("\n")


# ============================================================================
# Esempio 4: Query MongoDB con filtro
# ============================================================================

def example_mongodb_filtered():
    """Esempio di query MongoDB con filtro."""
    print("=" * 60)
    print("Esempio 4: Query MongoDB con filtro")
    print("=" * 60)
    
    connection_string = "mongodb://localhost:27017/"
    database_name = "testdb"
    collection_name = "users"
    query = {"age": {"$gt": 30}, "city": "Rome"}
    
    try:
        result = query_mongodb(
            connection_string,
            database_name,
            collection_name,
            query=query,
            limit=10
        )
        print(result)
    except Exception as e:
        print(f"Errore: {e}")
    
    print("\n")


# ============================================================================
# Esempio 5: Conversione manuale in TOON
# ============================================================================

def example_manual_conversion():
    """Esempio di conversione manuale in TOON."""
    print("=" * 60)
    print("Esempio 5: Conversione manuale in TOON")
    print("=" * 60)
    
    # Lista di dizionari
    data = [
        {"id": 1, "name": "Alice", "age": 30, "city": "Rome"},
        {"id": 2, "name": "Bob", "age": 25, "city": "Milan"},
        {"id": 3, "name": "Charlie", "age": 35, "city": "Naples"},
        {"id": 4, "name": "Diana", "age": 28, "city": "Turin"}
    ]
    
    toon_output = to_toon(data)
    print("Dati originali (Python):")
    print(data)
    print("\nFormato TOON:")
    print(toon_output)
    
    print("\n")
    
    # Dizionario singolo
    single_dict = {
        "user": {"name": "Alice", "age": 30},
        "address": {"street": "Via Roma", "number": 10, "city": "Rome"}
    }
    
    print("Dizionario annidato:")
    print(single_dict)
    print("\nFormato TOON:")
    print(to_toon(single_dict))
    
    print("\n")


# ============================================================================
# Esempio 6: Confronto TOON vs JSON (dimensioni)
# ============================================================================

def example_toon_vs_json():
    """Confronto tra formato TOON e JSON."""
    print("=" * 60)
    print("Esempio 6: Confronto TOON vs JSON")
    print("=" * 60)
    
    import json
    
    data = [
        {"id": 1, "name": "Alice", "age": 30, "city": "Rome"},
        {"id": 2, "name": "Bob", "age": 25, "city": "Milan"},
        {"id": 3, "name": "Charlie", "age": 35, "city": "Naples"}
    ]
    
    json_output = json.dumps(data, indent=2)
    toon_output = to_toon(data)
    
    print("JSON:")
    print(json_output)
    print(f"\nDimensione JSON: {len(json_output)} caratteri")
    
    print("\n" + "-" * 60 + "\n")
    
    print("TOON:")
    print(toon_output)
    print(f"\nDimensione TOON: {len(toon_output)} caratteri")
    
    reduction = ((len(json_output) - len(toon_output)) / len(json_output)) * 100
    print(f"\nRiduzione: {reduction:.1f}%")
    
    print("\n")


# ============================================================================
# Main
# ============================================================================

if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("ESEMPI DI UTILIZZO - TOON Query Library")
    print("=" * 60 + "\n")
    
    # Esempi che non richiedono database
    example_manual_conversion()
    example_toon_vs_json()
    
    # Esempi che richiedono database (commentati di default)
    # Decommenta per testare con database reali
    
    # example_sql_basic()
    # example_sql_parametrized()
    # example_mongodb_basic()
    # example_mongodb_filtered()
    
    print("=" * 60)
    print("Fine esempi")
    print("=" * 60)

