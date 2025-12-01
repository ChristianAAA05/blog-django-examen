#!/usr/bin/env bash
# Script de build para Render

set -o errexit  # Exit on error

# Instalar dependencias
pip install -r requirements.txt

# Recolectar archivos estáticos
python manage.py collectstatic --no-input

# Aplicar migraciones
python manage.py migrate
