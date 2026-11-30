#!/usr/bin/env bash
# Script de construcción para Render: se ejecuta en cada despliegue
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate

# Crea el administrador la primera vez, si se definieron las variables DJANGO_SUPERUSER_*
if [ -n "${DJANGO_SUPERUSER_EMAIL:-}" ]; then
  python manage.py createsuperuser --no-input || echo "El administrador ya existe."
fi
