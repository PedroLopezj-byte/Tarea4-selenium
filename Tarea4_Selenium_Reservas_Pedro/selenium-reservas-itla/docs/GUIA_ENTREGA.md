# Guía paso a paso para la entrega

## 1. Probar localmente
1. Instala Python 3.10+ y Google Chrome.
2. `pip install -r requirements.txt`
3. `pytest` -> deben pasar 15 pruebas y generarse `reports/reporte.html`.

## 2. GitHub (público)
1. Crea un repositorio público nuevo (distinto al de la Tarea 3).
2. `git init` -> `git add .` -> `git commit -m "Tarea 4 Selenium"` -> `git branch -M main`
3. `git remote add origin <URL>` -> `git push -u origin main`
4. Incluye `reports/reporte.html` y `reports/screenshots/`. Completa los enlaces en el README.

## 3. Jira (o Azure DevOps)
Jira: proyecto Scrum -> Importar issues desde CSV -> `docs/historias_jira.csv` (mapea Summary, Description,
Issue Type, Priority, Labels). Si falla, crea las 5 historias a mano con `docs/HISTORIAS_DE_USUARIO.md`.
Da acceso abierto/público y agrega al monitor. Prueba el enlace en incógnito.

## 4. Video (YouTube u OneDrive, NO Google Drive)
1. Ejecuta con navegador visible (`HEADLESS=0`).
2. Graba mostrando: tablero Jira, código, ejecución de las 15 pruebas y el `reporte.html` con capturas.
3. Súbelo como Público/No listado (YouTube) o enlace abierto (OneDrive).

## 5. Entrega
Pega GitHub, Jira/Azure y video en "Texto en línea". Verifica los 3 en incógnito. Nada por correo ni cambios
después de la fecha límite.
