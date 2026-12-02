# Pruebas Automatizadas con Selenium (Python) - Tarea 4

Proyecto individual: **Sistema de Reservas de Laboratorios** (Flask: login + CRUD de reservas con reglas de
negocio) y su suite de pruebas con **Selenium WebDriver + pytest** (sin Selenium IDE).

- **Autor:** Pedro Julio Lopez Mancebo - ITLA (matrícula 2025-1143)
- **Tablero de historias de usuario:** <PEGAR ENLACE DE JIRA/AZURE>
- **Video demostrativo:** <PEGAR ENLACE DE YOUTUBE/ONEDRIVE>

## Estructura
```
app/      Aplicación Flask (acceso, agenda, reservas, cancelaciones)
tests/    Pruebas Selenium con Page Object Model (5 historias x 3 tipos)
reports/  reporte.html (se genera) y screenshots/ (capturas automáticas)
docs/     Historias de usuario (md + csv para Jira) y guía de entrega
```

## Cobertura: 5 historias x 3 tipos = 15 pruebas
| Historia | Feliz | Negativa | Límites |
|---|---|---|---|
| HU-01 Acceso | ✔ | ✔ | ✔ |
| HU-02 Registrar reserva | ✔ | ✔ | ✔ |
| HU-03 Consultar/filtrar agenda | ✔ | ✔ | ✔ |
| HU-04 Modificar reserva | ✔ | ✔ | ✔ |
| HU-05 Cancelar con motivo | ✔ | ✔ | ✔ |

Elementos Selenium usados: campos de texto, `<select>`, radio, checkbox, `<input type="date">` (vía JavaScript),
`<textarea>`, filtros combinados, redirecciones y rutas protegidas.

## Ejecución
Requisitos: Python 3.10+ y Google Chrome (Selenium Manager descarga el driver solo).
```bash
python -m venv venv
venv\Scripts\activate           # Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
pytest                          # headless
```
Con navegador visible (para el video): Windows `set HEADLESS=0` y luego `pytest`; Linux/Mac `HEADLESS=0 pytest`.
App manual: `python -m app.main` -> http://127.0.0.1:5000 (usuario `coordinador`, clave `Lab#2026`).

## Resultados
Reporte: `reports/reporte.html` (con captura de cada escenario). Capturas: `reports/screenshots/`.
