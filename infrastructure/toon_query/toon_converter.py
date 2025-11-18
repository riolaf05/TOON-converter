"""
Convertitore TOON - Converte dati Python in formato TOON (Token-Oriented Object Notation).
"""

from typing import Any, Dict, List, Union
from datetime import datetime, date
from decimal import Decimal


def to_toon(data: Union[List, Dict, Any]) -> str:
    """
    Converte dati Python in formato TOON.
    
    Args:
        data: Dati da convertire (lista, dizionario o valore primitivo)
        
    Returns:
        Stringa in formato TOON
    """
    if isinstance(data, list):
        return _list_to_toon(data)
    elif isinstance(data, dict):
        return _dict_to_toon(data)
    else:
        return _value_to_toon(data)


def dict_to_toon(data: Union[List[Dict], Dict]) -> str:
    """
    Converte un dizionario o lista di dizionari in formato TOON.
    Funzione di convenienza per compatibilità con API precedenti.
    
    Args:
        data: Dizionario o lista di dizionari
        
    Returns:
        Stringa in formato TOON
    """
    return to_toon(data)


def _list_to_toon(data: List) -> str:
    """Converte una lista in formato TOON."""
    if not data:
        return "[]"
    
    # Se è una lista di dizionari con le stesse chiavi, usa formato compatto
    if all(isinstance(item, dict) for item in data) and len(data) > 0:
        first_keys = set(data[0].keys())
        if all(set(item.keys()) == first_keys for item in data):
            return _list_of_dicts_to_toon(data)
    
    # Altrimenti, formato lista standard
    items = [_value_to_toon(item) for item in data]
    return "[" + ",".join(items) + "]"


def _list_of_dicts_to_toon(data: List[Dict]) -> str:
    """
    Converte una lista di dizionari con le stesse chiavi in formato TOON compatto.
    Questo formato è ottimizzato per ridurre i token quando si passa a LLM.
    """
    if not data:
        return "[]"
    
    keys = list(data[0].keys())
    num_items = len(data)
    
    # Header: data[N]{key1,key2,...}:
    header = f"data[{num_items}]{{{','.join(keys)}}}:\n"
    
    # Righe di dati
    rows = []
    for item in data:
        values = [_value_to_toon(item.get(key)) for key in keys]
        rows.append("  " + ",".join(values))
    
    return header + "\n".join(rows)


def _dict_to_toon(data: Dict) -> str:
    """Converte un dizionario in formato TOON."""
    if not data:
        return "{}"
    
    items = []
    for key, value in data.items():
        key_str = _escape_key(str(key))
        value_str = _value_to_toon(value)
        items.append(f"{key_str}:{value_str}")
    
    return "{" + ",".join(items) + "}"


def _value_to_toon(value: Any) -> str:
    """Converte un valore primitivo in formato TOON."""
    if value is None:
        return "null"
    elif isinstance(value, bool):
        return "true" if value else "false"
    elif isinstance(value, (int, float, Decimal)):
        return str(value)
    elif isinstance(value, (datetime, date)):
        return f'"{value.isoformat()}"'
    elif isinstance(value, str):
        return _escape_string(value)
    elif isinstance(value, dict):
        return _dict_to_toon(value)
    elif isinstance(value, list):
        return _list_to_toon(value)
    else:
        # Per altri tipi, converti in stringa
        return _escape_string(str(value))


def _escape_string(s: str) -> str:
    """Escape di stringhe per formato TOON."""
    # Sostituisce caratteri speciali
    s = s.replace("\\", "\\\\")
    s = s.replace('"', '\\"')
    s = s.replace("\n", "\\n")
    s = s.replace("\r", "\\r")
    s = s.replace("\t", "\\t")
    return f'"{s}"'


def _escape_key(key: str) -> str:
    """Escape di chiavi per formato TOON."""
    # Le chiavi senza spazi o caratteri speciali non necessitano di escape
    if key.replace("_", "").replace("-", "").isalnum():
        return key
    return _escape_string(key)

