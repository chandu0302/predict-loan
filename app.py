"""
Flask application for Loan Approval Prediction.
This app serves the web interface and handles prediction requests using the trained ML model.
"""

from flask import Flask, render_template, request, jsonify
import numpy as np
import pandas as pd
import pickle
import os
from pathlib import Path

# Initialize Flask app
app = Flask(__name__)

# Set up paths
BASE_DIR = Path(__file__).resolve().parent
MODELS_DIR = BASE_DIR / 'models'

# Global variables to store loaded models and encoders
model = None
scaler = None
ohe = None
education_encoder = None
feature_names = None
categorical_mapping = None


def load_model_and_encoders():
    """
    Load the trained model and all encoders from pickle files.
    This is called once when the app starts.
    """
    global model, scaler, ohe, education_encoder, feature_names, categorical_mapping

    try:
        # Load model
        with open(MODELS_DIR / 'loan_approval_model.pkl', 'rb') as f:
            model = pickle.load(f)
        print("✓ Model loaded successfully")

        # Load scaler
        with open(MODELS_DIR / 'scaler.pkl', 'rb') as f:
            scaler = pickle.load(f)
        print("✓ Scaler loaded successfully")

        # Load OneHotEncoder
        with open(MODELS_DIR / 'one_hot_encoder.pkl', 'rb') as f:
            ohe = pickle.load(f)
        print("✓ OneHotEncoder loaded successfully")

        # Load Education encoder
        with open(MODELS_DIR / 'education_encoder.pkl', 'rb') as f:
            education_encoder = pickle.load(f)
        print("✓ Education encoder loaded successfully")

        # Load feature names
        with open(MODELS_DIR / 'feature_names.pkl', 'rb') as f:
            feature_names = pickle.load(f)
        print("✓ Feature names loaded successfully")

        # Load categorical mapping
        with open(MODELS_DIR / 'categorical_mapping.pkl', 'rb') as f:
            categorical_mapping = pickle.load(f)
        print("✓ Categorical mapping loaded successfully")

        return True
    except FileNotFoundError as e:
        print(f"✗ Error: {e}")
        print("Please run train_model.py first to generate the model files.")
        return False


def preprocess_input(data):
    """
    Preprocess the input data to match the training data format.
    
    Args:
        data: Dictionary containing user input from the form
        
    Returns:
        Numpy array ready for model prediction
    """
    try:
        # Create a dictionary with all features initialized to appropriate defaults
        processed_data = {}

        # Numerical features
        numerical_features = ['Applicant_Income', 'Coapplicant_Income', 'Age', 
                             'Dependents', 'Existing_Loans', 'Savings', 
                             'Collateral_Value', 'Loan_Amount', 'Loan_Term']

        for feature in numerical_features:
            processed_data[feature] = float(data.get(feature, 0))

        # Encode Education_Level
        education_level = data.get('Education_Level', 'Graduate')
        processed_data['Education_Level'] = education_encoder.transform([education_level])[0]

        # Get categorical features for OneHotEncoder
        categorical_features = ['Employment_Status', 'Marital_Status', 'Loan_Purpose', 
                               'Property_Area', 'Gender', 'Employer_Category']
        
        categorical_data = {feature: data.get(feature, 'Unknown') 
                          for feature in categorical_features}

        # Create DataFrame for consistency with training
        df = pd.DataFrame([{**processed_data, **categorical_data}])

        # Apply OneHotEncoding
        encoded = ohe.transform(df[categorical_features])
        encoded_df = pd.DataFrame(encoded, 
                                 columns=ohe.get_feature_names_out(categorical_features))

        # Combine numerical and encoded features
        df_processed = df.drop(columns=categorical_features)
        df_combined = pd.concat([df_processed, encoded_df], axis=1)

        # Add feature engineering
        df_combined['DTI_Ratio'] = float(data.get('DTI_Ratio', 0))
        df_combined['Credit_Score'] = float(data.get('Credit_Score', 0))
        df_combined['DTI_Ratio_sq'] = df_combined['DTI_Ratio'] ** 2
        df_combined['Credit_Score_sq'] = df_combined['Credit_Score'] ** 2

        # Drop the original features that should be removed
        df_combined = df_combined.drop(columns=['Credit_Score', 'DTI_Ratio'], errors='ignore')

        # Ensure all features are in the correct order
        X = df_combined[feature_names]

        # Scale the features
        X_scaled = scaler.transform(X)

        return X_scaled, True, None

    except Exception as e:
        return None, False, str(e)


def get_rejection_reason(data):
    """
    Determine rejection reason based on input conditions.
    Returns one professional rejection reason.
    """
    try:
        credit_score = float(data.get('Credit_Score', 0))
        dti_ratio = float(data.get('DTI_Ratio', 0))
        savings = float(data.get('Savings', 0))
        applicant_income = float(data.get('Applicant_Income', 0))
        loan_amount = float(data.get('Loan_Amount', 0))

        # Check conditions in order of priority
        if credit_score < 600:
            return "Low credit score reduces loan eligibility."
        elif dti_ratio > 0.43:
            return "Debt-to-income ratio exceeds acceptable limits."
        elif savings < (loan_amount * 0.1):  # Less than 10% of loan amount in savings
            return "Insufficient financial strength detected."
        elif applicant_income < 30000:
            return "Applicant classified as a non-potential client."
        else:
            # Default rejection reasons if no specific condition matches
            reasons = [
                "Credit profile does not meet approval requirements.",
                "Application does not meet underwriting criteria.",
                "Additional documentation required for approval."
            ]
            import random
            return random.choice(reasons)

    except Exception as e:
        # Fallback to random reason if there's an error
        reasons = [
            "Insufficient financial strength detected.",
            "Applicant classified as a non-potential client.",
            "Credit profile does not meet approval requirements.",
            "Debt-to-income ratio exceeds acceptable limits.",
            "Low credit score reduces loan eligibility."
        ]
        import random
        return random.choice(reasons)


@app.route('/')
def index():
    """Render the main prediction form page."""
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    """
    Handle prediction requests from the frontend.
    Expects JSON data with all required features.
    Returns JSON with prediction result and confidence.
    """
    try:
        # Get JSON data from request
        data = request.get_json()

        # Validate that required fields are present
        required_fields = ['Applicant_Income', 'Coapplicant_Income', 'Employment_Status',
                         'Age', 'Marital_Status', 'Dependents', 'Credit_Score',
                         'Existing_Loans', 'DTI_Ratio', 'Savings', 'Collateral_Value',
                         'Loan_Amount', 'Loan_Term', 'Loan_Purpose', 'Property_Area',
                         'Education_Level', 'Gender', 'Employer_Category']

        missing_fields = [field for field in required_fields if field not in data or data[field] == '']
        if missing_fields:
            return jsonify({
                'success': False,
                'error': f'Missing fields: {", ".join(missing_fields)}'
            }), 400

        # Preprocess the input data
        X_scaled, success, error = preprocess_input(data)

        if not success:
            return jsonify({
                'success': False,
                'error': f'Preprocessing error: {error}'
            }), 400

        # Make prediction
        prediction = int(model.predict(X_scaled)[0])
        probability = model.predict_proba(X_scaled)[0]

        # Convert prediction to human-readable format
        if prediction == 1:
            result = "✅ Loan Approved"
            decision = "Approved"
            message = "The applicant is eligible for the requested loan."
            rejection_reason = None
        else:
            result = "❌ Loan Not Approved"
            decision = "Not Approved"
            message = None
            # Select rejection reason based on input conditions
            rejection_reason = get_rejection_reason(data)

        confidence = float(probability[prediction] * 100)

        return jsonify({
            'success': True,
            'prediction': result,
            'decision': decision,
            'message': message,
            'rejection_reason': rejection_reason,
            'confidence': f'{confidence:.2f}%',
            'approved': bool(prediction == 1)
        })

    except Exception as e:
        print(f"Error during prediction: {str(e)}")
        return jsonify({
            'success': False,
            'error': f'Prediction error: {str(e)}'
        }), 500


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint to verify the app is running."""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None
    })


if __name__ == '__main__':
    # Load models and encoders on startup
    print("Loading model and encoders...")
    if load_model_and_encoders():
        print("\n✓ All models loaded successfully!")
        print("Starting Flask app...\n")
        # Run the Flask app
        app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        print("\n✗ Failed to load models. Please run train_model.py first.")
        exit(1)
