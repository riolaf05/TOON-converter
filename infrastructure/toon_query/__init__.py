"""
TOON Query Library - Una libreria Python per eseguire query su SQL e MongoDB
e restituire automaticamente i risultati in formato TOON.
"""

from .toon_converter import to_toon, dict_to_toon

__version__ = "0.1.0"
__all__ = [
    "to_toon",
    "dict_to_toon",
]

