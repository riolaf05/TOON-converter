"""
Modulo per eseguire query SQL e restituire risultati in formato TOON.
"""

from typing import Optional, Union, List, Dict, Any
from sqlalchemy import create_engine, text, Engine
from sqlalchemy.engine import Result
from .toon_converter import to_toon


def query_sql(
    connection_string: str,
    query: str,
    params: Optional[Dict[str, Any]] = None,
    return_toon: bool = True
) -> Union[str, List[Dict]]:
    """
    Esegue una query SQL e restituisce i risultati in formato TOON.
    
    Args:
        connection_string: Stringa di connessione SQLAlchemy (es. 'sqlite:///example.db',
                          'postgresql://user:pass@localhost/dbname')
        query: Query SQL da eseguire
        params: Parametri opzionali per la query (per query parametrizzate)
        return_toon: Se True, restituisce stringa TOON; se False, restituisce lista di dict
        
    Returns:
        Stringa in formato TOON o lista di dizionari
        
    Example:
        >>> result = query_sql('sqlite:///example.db', 'SELECT * FROM users WHERE age > :age', {'age': 30})
        >>> print(result)
    """
    engine = create_engine(connection_string)
    try:
        with engine.connect() as connection:
            if params:
                result = connection.execute(text(query), params)
            else:
                result = connection.execute(text(query))
            
            # Converti i risultati in lista di dizionari
            rows = _result_to_dicts(result)
            
            if return_toon:
                return to_toon(rows)
            else:
                return rows
    finally:
        engine.dispose()


def execute_sql(
    engine: Engine,
    query: str,
    params: Optional[Dict[str, Any]] = None,
    return_toon: bool = True
) -> Union[str, List[Dict]]:
    """
    Esegue una query SQL usando un engine SQLAlchemy esistente.
    
    Args:
        engine: Engine SQLAlchemy già creato
        query: Query SQL da eseguire
        params: Parametri opzionali per la query
        return_toon: Se True, restituisce stringa TOON; se False, restituisce lista di dict
        
    Returns:
        Stringa in formato TOON o lista di dizionari
    """
    with engine.connect() as connection:
        if params:
            result = connection.execute(text(query), params)
        else:
            result = connection.execute(text(query))
        
        rows = _result_to_dicts(result)
        
        if return_toon:
            return to_toon(rows)
        else:
            return rows


def _result_to_dicts(result: Result) -> List[Dict]:
    """Converte un Result SQLAlchemy in lista di dizionari."""
    rows = []
    for row in result:
        # Converte la row in dizionario
        row_dict = {}
        for key, value in row._mapping.items():
            row_dict[key] = value
        rows.append(row_dict)
    return rows

