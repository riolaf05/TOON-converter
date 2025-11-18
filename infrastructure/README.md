# Infrastructure - TOON Converter AWS

Questa directory contiene l'infrastruttura Terraform per deployare su AWS una Lambda function e un API Gateway che consente di convertire JSON in formato TOON tramite un endpoint REST.

## Architettura

```
┌─────────────┐
│   Client    │
└──────┬──────┘
       │ HTTP POST
       │ JSON Body
       ▼
┌──────────────────┐
│   API Gateway    │
│   /convert       │
└──────┬───────────┘
       │ Invoke
       ▼
┌──────────────────┐
│  Lambda Function │
│  toon-converter  │
└──────┬───────────┘
       │
       ▼
┌──────────────────┐
│  TOON Converter  │
│  (Python)        │
└──────────────────┘
       │
       ▼
   TOON Format
```

## Componenti

- **AWS Lambda**: Funzione Python che converte JSON in TOON
- **API Gateway**: Endpoint REST `/convert` che accetta POST requests
- **IAM Roles**: Permessi necessari per Lambda e API Gateway
- **CloudWatch Logs**: Logging automatico delle richieste

## Prerequisiti

1. **AWS Account** con credenziali configurate
2. **Terraform** >= 1.0 installato
3. **AWS CLI** configurato (opzionale, per test)
4. **Python 3.11** (per test locali)

### Installazione Terraform

**Windows (PowerShell):**
```powershell
choco install terraform
```

**macOS:**
```bash
brew install terraform
```

**Linux:**
```bash
# Scarica da https://www.terraform.io/downloads
# O usa il package manager della tua distribuzione
```

### Configurazione AWS

Configura le credenziali AWS usando uno dei seguenti metodi:

1. **AWS CLI:**
   ```bash
   aws configure
   ```

2. **Variabili d'ambiente:**
   ```bash
   export AWS_ACCESS_KEY_ID="your-access-key"
   export AWS_SECRET_ACCESS_KEY="your-secret-key"
   export AWS_DEFAULT_REGION="us-east-1"
   ```

3. **File credentials** (`~/.aws/credentials`):
   ```ini
   [default]
   aws_access_key_id = your-access-key
   aws_secret_access_key = your-secret-key
   ```

## Setup e Deploy

### 1. Preparazione del Package Lambda

Prima di eseguire Terraform, devi creare il package Lambda:

**Windows (PowerShell):**
```powershell
cd infrastructure
.\build_lambda_package.ps1
```

**Linux/macOS:**
```bash
cd infrastructure
chmod +x build_lambda_package.sh
./build_lambda_package.sh
```

Questo script crea la directory `lambda_package/` con tutto il codice necessario per la Lambda.

### 2. Inizializzazione Terraform

```bash
cd infrastructure
terraform init
```

Questo comando scarica i provider necessari (AWS, Archive).

### 3. Pianificazione del Deploy

```bash
terraform plan
```

Questo mostra un preview delle risorse che verranno create.

### 4. Deploy

```bash
terraform apply
```

Terraform chiederà conferma. Digita `yes` per procedere.

### 5. Ottenere l'URL dell'API

Dopo il deploy, l'URL dell'API sarà mostrato negli output:

```bash
terraform output api_gateway_url
```

Oppure visualizza tutti gli output:

```bash
terraform output
```

## Utilizzo dell'API

### Endpoint

```
POST https://{api-id}.execute-api.{region}.amazonaws.com/{stage}/convert
```

### Headers

```
Content-Type: application/json
```

### Request Body

Invia un JSON valido nel body della richiesta:

```json
{
  "users": [
    {"id": 1, "name": "Alice", "age": 30, "city": "Rome"},
    {"id": 2, "name": "Bob", "age": 25, "city": "Milan"}
  ]
}
```

### Response

**Successo (200):**
```
Content-Type: text/plain

data[2]{id,name,age,city}:
  1,"Alice",30,"Rome"
  2,"Bob",25,"Milan"
```

**Errore (400/500):**
```json
{
  "error": "Descrizione dell'errore",
  "message": "Dettagli aggiuntivi"
}
```

### Esempi di Utilizzo

#### cURL

```bash
curl -X POST https://{api-id}.execute-api.{region}.amazonaws.com/prod/convert \
  -H "Content-Type: application/json" \
  -d '{
    "users": [
      {"id": 1, "name": "Alice", "age": 30},
      {"id": 2, "name": "Bob", "age": 25}
    ]
  }'
```

#### Python

```python
import requests
import json

url = "https://{api-id}.execute-api.{region}.amazonaws.com/prod/convert"

data = {
    "users": [
        {"id": 1, "name": "Alice", "age": 30, "city": "Rome"},
        {"id": 2, "name": "Bob", "age": 25, "city": "Milan"}
    ]
}

response = requests.post(url, json=data)
print(response.text)
```

#### JavaScript/Node.js

```javascript
const fetch = require('node-fetch');

const url = 'https://{api-id}.execute-api.{region}.amazonaws.com/prod/convert';

const data = {
  users: [
    { id: 1, name: 'Alice', age: 30, city: 'Rome' },
    { id: 2, name: 'Bob', age: 25, city: 'Milan' }
  ]
};

fetch(url, {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify(data)
})
  .then(response => response.text())
  .then(toon => console.log(toon))
  .catch(error => console.error('Error:', error));
```

#### PowerShell

```powershell
$url = "https://{api-id}.execute-api.{region}.amazonaws.com/prod/convert"

$body = @{
    users = @(
        @{ id = 1; name = "Alice"; age = 30; city = "Rome" }
        @{ id = 2; name = "Bob"; age = 25; city = "Milan" }
    )
} | ConvertTo-Json

$response = Invoke-RestMethod -Uri $url -Method Post -Body $body -ContentType "application/json"
Write-Output $response
```

## Configurazione

### Variabili Terraform

Puoi personalizzare il deploy modificando le variabili in `variables.tf` o passandole al comando:

```bash
terraform apply -var="aws_region=eu-west-1" -var="function_name=my-toon-converter"
```

Variabili principali:

- `aws_region`: Regione AWS (default: `us-east-1`)
- `function_name`: Nome della Lambda (default: `toon-converter`)
- `lambda_runtime`: Runtime Python (default: `python3.11`)
- `lambda_timeout`: Timeout in secondi (default: `30`)
- `lambda_memory_size`: Memoria in MB (default: `128`)
- `api_stage_name`: Nome dello stage API (default: `prod`)
- `environment`: Ambiente (default: `prod`)

### File terraform.tfvars (Opzionale)

Crea un file `terraform.tfvars` per definire le variabili:

```hcl
aws_region        = "eu-west-1"
function_name     = "toon-converter"
lambda_runtime    = "python3.11"
lambda_timeout    = 30
lambda_memory_size = 256
api_stage_name    = "prod"
environment       = "prod"

tags = {
  Project     = "TOON-Converter"
  ManagedBy   = "Terraform"
  Environment = "prod"
  Team        = "Data-Engineering"
}
```

## Monitoraggio e Logging

### CloudWatch Logs

I log della Lambda sono automaticamente inviati a CloudWatch Logs. Puoi visualizzarli:

1. **AWS Console**: Vai a CloudWatch > Log groups > `/aws/lambda/toon-converter`
2. **AWS CLI**:
   ```bash
   aws logs tail /aws/lambda/toon-converter --follow
   ```

### Metriche

Le metriche Lambda sono disponibili in CloudWatch:
- Invocazioni
- Errori
- Durata
- Memoria utilizzata

## Costi Stimati

Con l'uso tipico, i costi sono molto bassi grazie al Free Tier AWS:

- **Lambda**: 1M richieste gratuite/mese, poi $0.20 per 1M richieste
- **API Gateway**: 1M richieste gratuite/mese, poi $3.50 per 1M richieste
- **CloudWatch Logs**: 5GB gratuiti/mese

Per la maggior parte dei casi d'uso, rimani nel Free Tier.

## Troubleshooting

### Errore: "Module not found"

Assicurati di aver eseguito `build_lambda_package.sh` o `build_lambda_package.ps1` prima di `terraform apply`.

### Errore: "Access Denied"

Verifica che le credenziali AWS abbiano i permessi necessari:
- `lambda:*`
- `apigateway:*`
- `iam:*`
- `logs:*`

### Errore: "Invalid JSON"

Verifica che il body della richiesta sia un JSON valido e che il Content-Type sia `application/json`.

### Lambda Timeout

Se la Lambda va in timeout, aumenta il valore di `lambda_timeout` in `variables.tf`.

## Aggiornamento del Codice

Dopo aver modificato il codice Lambda:

1. Ricrea il package:
   ```bash
   ./build_lambda_package.sh  # o .ps1 su Windows
   ```

2. Riapplica Terraform:
   ```bash
   terraform apply
   ```

Terraform rileverà automaticamente le modifiche e aggiornerà la Lambda.

## Distruzione delle Risorse

Per rimuovere tutte le risorse create:

```bash
terraform destroy
```

**Attenzione**: Questo elimina tutte le risorse, inclusi log e metriche.

## Sicurezza

### Raccomandazioni

1. **API Keys**: Considera di aggiungere API Keys per limitare l'accesso
2. **Rate Limiting**: Configura throttling su API Gateway
3. **VPC**: Se necessario, configura la Lambda in una VPC
4. **Encryption**: Abilita encryption at rest per i log
5. **WAF**: Considera AWS WAF per protezione aggiuntiva

### Esempio: Aggiungere API Key

```hcl
resource "aws_api_gateway_api_key" "toon_api_key" {
  name = "toon-converter-api-key"
}

resource "aws_api_gateway_usage_plan" "toon_usage_plan" {
  name = "toon-converter-usage-plan"

  api_stages {
    api_id = aws_api_gateway_rest_api.toon_api.id
    stage  = aws_api_gateway_deployment.api_deployment.stage_name
  }

  quota_settings {
    limit  = 10000
    period = "MONTH"
  }

  throttle_settings {
    burst_limit = 20
    rate_limit  = 10
  }
}

resource "aws_api_gateway_usage_plan_key" "toon_usage_plan_key" {
  key_id        = aws_api_gateway_api_key.toon_api_key.id
  key_type      = "API_KEY"
  usage_plan_id = aws_api_gateway_usage_plan.toon_usage_plan.id
}
```

## Supporto

Per problemi o domande:
1. Controlla i log CloudWatch
2. Verifica la configurazione Terraform
3. Consulta la documentazione AWS per Lambda e API Gateway

## Riferimenti

- [Terraform AWS Provider](https://registry.terraform.io/providers/hashicorp/aws/latest/docs)
- [AWS Lambda Documentation](https://docs.aws.amazon.com/lambda/)
- [AWS API Gateway Documentation](https://docs.aws.amazon.com/apigateway/)
- [TOON: Why It Matters More Than You Think](https://medium.com/@frulouis/toon-why-it-matters-more-than-you-think-0480f8538d0a)

