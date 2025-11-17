"""
Modulo per eseguire query MongoDB e restituire risultati in formato TOON.
"""

from typing import Optional, Union, List, Dict, Any
from pymongo import MongoClient
from pymongo.database import Database
from pymongo.collection import Collection
from bson import ObjectId
from .toon_converter import to_toon


def query_mongodb(
    connection_string: str,
    database_name: str,
    collection_name: str,
    query: Optional[Dict[str, Any]] = None,
    projection: Optional[Dict[str, Any]] = None,
    limit: Optional[int] = None,
    return_toon: bool = True
) -> Union[str, List[Dict]]:
    """
    Esegue una query MongoDB e restituisce i risultati in formato TOON.
    
    Args:
        connection_string: Stringa di connessione MongoDB (es. 'mongodb://localhost:27017/')
        database_name: Nome del database
        collection_name: Nome della collezione
        query: Query MongoDB (filtro), default è {} (tutti i documenti)
        projection: Proiezione per selezionare campi specifici
        limit: Limite di documenti da restituire
        return_toon: Se True, restituisce stringa TOON; se False, restituisce lista di dict
        
    Returns:
        Stringa in formato TOON o lista di dizionari
        
    Example:
        >>> result = query_mongodb(
        ...     'mongodb://localhost:27017/',
        ...     'mydb',
        ...     'users',
        ...     {'age': {'$gt': 30}}
        ... )
        >>> print(result)
    """
    client = MongoClient(connection_string)
    try:
        db = client[database_name]
        collection = db[collection_name]
        
        cursor = collection.find(query or {}, projection)
        
        if limit:
            cursor = cursor.limit(limit)
        
        documents = list(cursor)
        
        # Converti ObjectId in stringhe per serializzazione
        documents = _convert_objectids(documents)
        
        if return_toon:
            return to_toon(documents)
        else:
            return documents
    finally:
        client.close()


def execute_mongo(
    collection: Collection,
    query: Optional[Dict[str, Any]] = None,
    projection: Optional[Dict[str, Any]] = None,
    limit: Optional[int] = None,
    return_toon: bool = True
) -> Union[str, List[Dict]]:
    """
    Esegue una query MongoDB usando una collezione esistente.
    
    Args:
        collection: Collezione MongoDB già creata
        query: Query MongoDB (filtro), default è {} (tutti i documenti)
        projection: Proiezione per selezionare campi specifici
        limit: Limite di documenti da restituire
        return_toon: Se True, restituisce stringa TOON; se False, restituisce lista di dict
        
    Returns:
        Stringa in formato TOON o lista di dizionari
    """
    cursor = collection.find(query or {}, projection)
    
    if limit:
        cursor = cursor.limit(limit)
    
    documents = list(cursor)
    
    # Converti ObjectId in stringhe per serializzazione
    documents = _convert_objectids(documents)
    
    if return_toon:
        return to_toon(documents)
    else:
        return documents


def _convert_objectids(data: Any) -> Any:
    """
    Converte ricorsivamente ObjectId in stringhe per serializzazione.
    """
    if isinstance(data, ObjectId):
        return str(data)
    elif isinstance(data, dict):
        return {key: _convert_objectids(value) for key, value in data.items()}
    elif isinstance(data, list):
        return [_convert_objectids(item) for item in data]
    else:
        return data

