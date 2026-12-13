@echo off
cd /d "%~dp0"
set "PY=.venv\Scripts\python.exe"
if not exist "%PY%" set "PY=..\.venv\Scripts\python.exe"
set "SITE="
for /f "delims=" %%i in ('%PY% manage.py export_site') do set "SITE=%%i"
if not defined SITE goto done
if not exist "%SITE%\index.html" goto done
set "VC=vercel.cmd"
if exist "..\deploy-tools\node_modules\.bin\vercel.cmd" set "VC=%CD%\..\deploy-tools\node_modules\.bin\vercel.cmd"
call "%VC%" link --cwd "%SITE%" --project isaac-rafimbi --scope izzo3 --yes || goto done
call "%VC%" deploy --cwd "%SITE%" --prod --yes
:done
pause
