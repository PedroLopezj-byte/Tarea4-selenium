#!/usr/bin/env bash
# Linux/Mac: ./ejecutar_pruebas.sh   (HEADLESS=0 ./ejecutar_pruebas.sh para ver el navegador)
cd "$(dirname "$0")"
[ -d venv ] || python3 -m venv venv
venv/bin/python -m pip install -q -r requirements.txt
venv/bin/python -m pytest
echo "Reporte generado en: reports/reporte.html"
