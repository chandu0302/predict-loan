"""
Configuration file for the Loan Approval Prediction System
"""

import os
from pathlib import Path

# Get the project root directory
BASE_DIR = Path(__file__).resolve().parent

# Flask Configuration
SECRET_KEY = 'your-secret-key-change-in-production'
DEBUG = True
TESTING = False

# Model Configuration
MODELS_DIR = BASE_DIR / 'models'

# Model file paths
MODEL_PATH = MODELS_DIR / 'loan_approval_model.pkl'
SCALER_PATH = MODELS_DIR / 'scaler.pkl'
OHE_PATH = MODELS_DIR / 'one_hot_encoder.pkl'
EDUCATION_ENCODER_PATH = MODELS_DIR / 'education_encoder.pkl'
FEATURE_NAMES_PATH = MODELS_DIR / 'feature_names.pkl'
CATEGORICAL_MAPPING_PATH = MODELS_DIR / 'categorical_mapping.pkl'

# Prediction Configuration
PREDICTION_THRESHOLD = 0.5  # Confidence threshold for predictions
MAX_REQUEST_SIZE = 1024 * 1024  # 1MB max request size

# Categorical Features Configuration
CATEGORICAL_FEATURES = {
    'Employment_Status': ['Salaried', 'Self-employed', 'Unemployed'],
    'Marital_Status': ['Single', 'Married', 'Divorced', 'Widowed'],
    'Loan_Purpose': ['Home', 'Car', 'Business', 'Personal', 'Education'],
    'Property_Area': ['Urban', 'Semiurban', 'Rural'],
    'Gender': ['Male', 'Female'],
    'Employer_Category': ['Private', 'Government', 'Unemployed'],
    'Education_Level': ['Graduate', 'Not Graduate']
}

# Numerical Features Configuration
NUMERICAL_FEATURES = {
    'Applicant_Income': {'min': 0, 'max': 1000000, 'unit': 'USD'},
    'Coapplicant_Income': {'min': 0, 'max': 1000000, 'unit': 'USD'},
    'Age': {'min': 18, 'max': 100, 'unit': 'years'},
    'Credit_Score': {'min': 300, 'max': 850, 'unit': 'points'},
    'DTI_Ratio': {'min': 0, 'max': 1, 'unit': 'ratio'},
    'Savings': {'min': 0, 'max': 1000000, 'unit': 'USD'},
    'Collateral_Value': {'min': 0, 'max': 1000000, 'unit': 'USD'},
    'Loan_Amount': {'min': 0, 'max': 1000000, 'unit': 'USD'},
    'Loan_Term': {'min': 1, 'max': 360, 'unit': 'months'},
    'Existing_Loans': {'min': 0, 'max': 10, 'unit': 'count'},
    'Dependents': {'min': 0, 'max': 20, 'unit': 'count'}
}

# Ensure models directory exists
os.makedirs(MODELS_DIR, exist_ok=True)

# Application Settings
APP_NAME = 'Loan Predict'
APP_VERSION = '1.0.0'
APP_DESCRIPTION = 'Loan Approval Prediction System using Machine Learning'

# Logging Configuration
LOG_LEVEL = 'INFO'
LOG_FILE = BASE_DIR / 'logs' / 'app.log'
os.makedirs(LOG_FILE.parent, exist_ok=True)

# Performance Configuration
ENABLE_CACHING = True
CACHE_TTL = 3600  # 1 hour in seconds

# Validation Configuration
STRICT_VALIDATION = True
ALLOW_PARTIAL_UPDATES = False
