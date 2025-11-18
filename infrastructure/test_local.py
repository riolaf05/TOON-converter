"""
Script per testare localmente la Lambda function prima del deploy.
"""

import json
from lambda_function import lambda_handler


def test_simple_dict():
    """Test con un dizionario semplice."""
    print("=" * 60)
    print("Test 1: Dizionario semplice")
    print("=" * 60)
    
    event = {
        "body": json.dumps({
            "name": "Alice",
            "age": 30,
            "city": "Rome"
        })
    }
    
    response = lambda_handler(event, None)
    print(f"Status Code: {response['statusCode']}")
    print(f"Response Body:\n{response['body']}")
    print()


def test_list_of_dicts():
    """Test con lista di dizionari."""
    print("=" * 60)
    print("Test 2: Lista di dizionari")
    print("=" * 60)
    
    event = {
        "body": json.dumps({
            "users": [
                {"id": 1, "name": "Alice", "age": 30, "city": "Rome"},
                {"id": 2, "name": "Bob", "age": 25, "city": "Milan"},
                {"id": 3, "name": "Charlie", "age": 35, "city": "Naples"}
            ]
        })
    }
    
    response = lambda_handler(event, None)
    print(f"Status Code: {response['statusCode']}")
    print(f"Response Body:\n{response['body']}")
    print()


def test_nested_structure():
    """Test con struttura annidata."""
    print("=" * 60)
    print("Test 3: Struttura annidata")
    print("=" * 60)
    
    event = {
        "body": json.dumps({
            "user": {
                "name": "Alice",
                "age": 30,
                "address": {
                    "street": "Via Roma",
                    "number": 10,
                    "city": "Rome"
                }
            }
        })
    }
    
    response = lambda_handler(event, None)
    print(f"Status Code: {response['statusCode']}")
    print(f"Response Body:\n{response['body']}")
    print()


def test_empty_body():
    """Test con body vuoto."""
    print("=" * 60)
    print("Test 4: Body vuoto (errore atteso)")
    print("=" * 60)
    
    event = {
        "body": json.dumps({})
    }
    
    response = lambda_handler(event, None)
    print(f"Status Code: {response['statusCode']}")
    print(f"Response Body:\n{response['body']}")
    print()


def test_invalid_json():
    """Test con JSON non valido."""
    print("=" * 60)
    print("Test 5: JSON non valido (errore atteso)")
    print("=" * 60)
    
    event = {
        "body": "{invalid json}"
    }
    
    response = lambda_handler(event, None)
    print(f"Status Code: {response['statusCode']}")
    print(f"Response Body:\n{response['body']}")
    print()


if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("TEST LOCALI - Lambda Function TOON Converter")
    print("=" * 60 + "\n")
    
    test_simple_dict()
    test_list_of_dicts()
    test_nested_structure()
    test_empty_body()
    test_invalid_json()
    
    print("=" * 60)
    print("Fine test")
    print("=" * 60)

