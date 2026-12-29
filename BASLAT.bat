@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  where py >nul 2>nul
  if errorlevel 1 (
    python -m venv .venv
  ) else (
    py -m venv .venv
  )
  if errorlevel 1 goto :fail
)
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto :fail
echo.
echo DIGI-ROAD: http://127.0.0.1:5000
".venv\Scripts\python.exe" app.py
pause
exit /b
:fail
echo Kurulum basarisiz. Python ve internet baglantisini kontrol edin.
pause
exit /b 1
