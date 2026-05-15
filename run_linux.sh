#!/bin/bash

# Loan Predict - Loan Approval Prediction System
# Linux/Mac Bash Script to Start the Application

echo ""
echo "========================================================"
echo "Loan Predict - Loan Approval Prediction System"
echo "========================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 is not installed"
    echo "Please install Python 3.8+ from https://www.python.org/"
    exit 1
fi

# Check Python version
python_version=$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
echo "[INFO] Python version: $python_version"

# Check if models directory exists
if [ ! -d "models" ]; then
    echo "[INFO] Models directory not found. Running training first..."
    echo ""
    python3 train_model.py
    if [ $? -ne 0 ]; then
        echo "[ERROR] Model training failed!"
        exit 1
    fi
    echo ""
fi

# Check if required packages are installed
echo "[INFO] Checking dependencies..."
python3 -c "import flask, pandas, numpy, sklearn" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "[WARNING] Some packages are missing. Installing requirements..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "[ERROR] Failed to install requirements!"
        exit 1
    fi
fi

echo ""
echo "[INFO] Starting Flask application..."
echo "[INFO] Open your browser and go to: http://localhost:5000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Run the Flask app
python3 app.py

if [ $? -ne 0 ]; then
    echo ""
    echo "[ERROR] Failed to start the application!"
    exit 1
fi
