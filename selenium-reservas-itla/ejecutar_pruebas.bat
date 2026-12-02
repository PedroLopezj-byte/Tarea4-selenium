@echo off
rem Doble clic para ejecutar las 15 pruebas Selenium y abrir el reporte HTML.
rem Uso opcional:  ejecutar_pruebas.bat visible   (muestra el navegador)
cd /d "%~dp0"
where python >nul 2>nul
if errorlevel 1 (
  echo No se encontro Python. Instale Python 3.10 o superior desde python.org y vuelva a intentar.
  pause
  exit /b 1
)
if not exist venv\Scripts\python.exe (
  echo Creando entorno virtual...
  python -m venv venv
)
echo Instalando dependencias...
venv\Scripts\python.exe -m pip install -q -r requirements.txt
if /i "%1"=="visible" set HEADLESS=0
echo Ejecutando pruebas (requiere Google Chrome)...
venv\Scripts\python.exe -m pytest
echo.
echo Reporte generado en: reports\reporte.html
if exist reports\reporte.html start "" reports\reporte.html
pause
