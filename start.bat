@echo off
cd /d "%~dp0"
where python >nul 2>nul
if errorlevel 1 (echo Python not found. Install Python and add it to PATH. & pause & exit /b 1)
if not exist .venv\Scripts\python.exe (
  python -m venv .venv
  if errorlevel 1 (echo Could not create virtual environment. & pause & exit /b 1)
)
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 (echo Package installation failed. & pause & exit /b 1)
echo Open http://127.0.0.1:5000/ in your browser.
.venv\Scripts\python.exe app.py
pause
