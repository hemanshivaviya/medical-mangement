@echo off
REM Quick Start Script for Sahjanand Medical Project (Command Prompt version)

echo === Sahjanand Medical - Quick Start ===
echo.

REM Check if virtual environment exists
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
    echo Virtual environment created!
)

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

REM Check and install dependencies
echo Checking dependencies...
python -c "import django" 2>nul
if errorlevel 1 (
    echo Installing dependencies...
    python -m pip install --upgrade pip
    python -m pip install -r requirements.txt
    echo Dependencies installed!
) else (
    echo Dependencies already installed!
)

REM Run migrations
echo Running database migrations...
python manage.py migrate

REM Start the server
echo.
echo Starting development server...
echo Server will be available at: http://127.0.0.1:8000/
echo Press Ctrl+C to stop the server
echo.

python manage.py runserver

