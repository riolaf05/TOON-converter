# Script PowerShell per creare il package Lambda

$ErrorActionPreference = "Stop"

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$PackageDir = Join-Path $ScriptDir "lambda_package"

Write-Host "Creazione package Lambda..." -ForegroundColor Green

# Pulisci directory package se esiste
if (Test-Path $PackageDir) {
    Remove-Item -Path $PackageDir -Recurse -Force
}

# Crea directory package
New-Item -ItemType Directory -Path $PackageDir -Force | Out-Null

# Copia il codice Lambda
Copy-Item -Path (Join-Path $ScriptDir "lambda_function.py") -Destination $PackageDir -Force

# Copia il modulo toon_query
Copy-Item -Path (Join-Path $ScriptDir "toon_query") -Destination $PackageDir -Recurse -Force

Write-Host "Package creato in: $PackageDir" -ForegroundColor Green
Write-Host "Pronto per il deploy con Terraform!" -ForegroundColor Green

