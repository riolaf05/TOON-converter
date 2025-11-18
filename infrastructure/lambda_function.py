"""
AWS Lambda function per convertire JSON in formato TOON.
"""

import json
from toon_query import to_toon


def lambda_handler(event, context):
    """
    Handler principale della Lambda function.
    
    Args:
        event: Evento API Gateway contenente il body della richiesta
        context: Contesto Lambda (non utilizzato)
    
    Returns:
        Risposta API Gateway con status code e body
    """
    try:
        # Estrai il body dalla richiesta
        if isinstance(event.get('body'), str):
            body = json.loads(event['body'])
        else:
            body = event.get('body', {})
        
        # Se il body è vuoto, restituisci errore
        if not body:
            return {
                'statusCode': 400,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'error': 'Body vuoto. Fornisci un JSON valido da convertire in TOON.'
                })
            }
        
        # Converti il JSON in TOON
        toon_result = to_toon(body)
        
        # Restituisci il risultato
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'text/plain',
                'Access-Control-Allow-Origin': '*'
            },
            'body': toon_result
        }
    
    except json.JSONDecodeError as e:
        return {
            'statusCode': 400,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'error': 'JSON non valido',
                'message': str(e)
            })
        }
    
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'error': 'Errore interno del server',
                'message': str(e)
            })
        }

