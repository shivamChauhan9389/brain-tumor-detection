@echo off
echo === Brain Tumor Detection Setup ===
echo.

echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not in PATH!
    echo Please install Python 3.7 or higher from https://python.org
    pause
    exit /b 1
)

echo Installing requirements...
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo Failed to install requirements!
    pause
    exit /b 1
)

echo.
echo Setup complete! You can now run:
echo jupyter notebook braintumour.ipynb
echo.
pause