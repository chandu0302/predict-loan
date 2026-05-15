@echo off
REM Loan Predict - Loan Approval Prediction System
REM Windows Batch Script to Start the Application

echo.
echo ========================================================
echo Loan Predict - Loan Approval Prediction System
echo ========================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

REM Check if models directory exists
if not exist "models" (
    echo [INFO] Models directory not found. Running training first...
    echo.
    python train_model.py
    if errorlevel 1 (
        echo [ERROR] Model training failed!
        pause
        exit /b 1
    )
    echo.
)

REM Check if required packages are installed
echo [INFO] Checking dependencies...
python -c "import flask, pandas, numpy, sklearn" >nul 2>&1
if errorlevel 1 (
    echo [WARNING] Some packages are missing. Installing requirements...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERROR] Failed to install requirements!
        pause
        exit /b 1
    )
)

echo.
echo [INFO] Starting Flask application...
echo [INFO] Open your browser and go to: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.

REM Run the Flask app
python app.py

if errorlevel 1 (
    echo.
    echo [ERROR] Failed to start the application!
    pause
    exit /b 1
)

pause
