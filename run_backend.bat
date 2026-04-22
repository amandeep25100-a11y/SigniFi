@echo off
setlocal
cd /d "%~dp0backend"

where python >nul 2>&1
if errorlevel 1 (
	echo Python is not available on PATH. Install Python 3.11+ and try again.
	pause
	exit /b 1
)

python -m pip install -r requirements.txt
if errorlevel 1 (
	echo Failed to install backend dependencies.
	pause
	exit /b 1
)

python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
pause
