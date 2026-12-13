@echo off
cd /d "%~dp0"
set "PY=.venv\Scripts\python.exe"
if not exist "%PY%" set "PY=..\.venv\Scripts\python.exe"
if not exist "%PY%" (
  py -3 -m venv .venv || goto fail
  set "PY=.venv\Scripts\python.exe"
)
"%PY%" -c "import django, PIL" 2>nul
if errorlevel 1 "%PY%" -m pip install -r requirements.txt --disable-pip-version-check || goto fail
"%PY%" manage.py setup_editor || goto fail
start "" /b "%PY%" open_editor.py
"%PY%" manage.py runserver 127.0.0.1:8127 --noreload
:fail
pause
