@echo off
cd /d "%~dp0"
set "PY=.venv\Scripts\python.exe"
if not exist "%PY%" set "PY=..\.venv\Scripts\python.exe"
if not exist "%PY%" (
  py -3 -m venv .venv || goto fail
  set "PY=.venv\Scripts\python.exe"
)
"%PY%" -m pip install -r requirements.txt --disable-pip-version-check || goto fail
"%PY%" manage.py setup_editor || goto fail
start "" /b "%PY%" -c "import time, webbrowser; time.sleep(3); webbrowser.open('http://127.0.0.1:8000/admin/')"
"%PY%" manage.py runserver 127.0.0.1:8000 --noreload
:fail
pause
