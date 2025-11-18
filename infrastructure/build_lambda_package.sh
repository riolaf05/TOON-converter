#!/bin/bash
# Script per creare il package Lambda

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PACKAGE_DIR="$SCRIPT_DIR/lambda_package"

echo "Creazione package Lambda..."

# Pulisci directory package se esiste
if [ -d "$PACKAGE_DIR" ]; then
    rm -rf "$PACKAGE_DIR"
fi

# Crea directory package
mkdir -p "$PACKAGE_DIR"

# Copia il codice Lambda
cp "$SCRIPT_DIR/lambda_function.py" "$PACKAGE_DIR/"

# Copia il modulo toon_query
cp -r "$SCRIPT_DIR/toon_query" "$PACKAGE_DIR/"

echo "Package creato in: $PACKAGE_DIR"
echo "Pronto per il deploy con Terraform!"

