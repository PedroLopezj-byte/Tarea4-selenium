@echo off
rem Doble clic para iniciar la aplicacion y abrirla en el navegador.
rem Usuario: coordinador   Clave: Lab#2026   (Ctrl+C para detenerla)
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
venv\Scripts\python.exe -m pip install -q -r requirements.txt
start "" http://127.0.0.1:5000
venv\Scripts\python.exe -m app.main
pause
