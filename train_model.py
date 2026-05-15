"""
Script to train the loan approval model and save encoders/scalers for the Flask app.
This script preprocesses the data, trains the Naive Bayes model, and saves all necessary
artifacts for the web application to make predictions.
"""

import pandas as pd
import numpy as np
import pickle
import os
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import LabelEncoder, OneHotEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# Define the project root
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
MODELS_DIR = os.path.join(PROJECT_ROOT, 'models')

# Create models directory if it doesn't exist
os.makedirs(MODELS_DIR, exist_ok=True)

# Find the data file
print("Loading data...")
possible_paths = [
    os.path.join(PROJECT_ROOT, 'loan_approval_data.csv'),  # Same directory
    os.path.join(PROJECT_ROOT, '..', 'loan_approval_data.csv'),  # Parent directory
]

data_path = None
for path in possible_paths:
    if os.path.exists(path):
        data_path = path
        break

if data_path is None:
    print("Error: loan_approval_data.csv not found!")
    print("Please place the CSV file in one of these locations:")
    for path in possible_paths:
        print(f"  - {path}")
    exit(1)

print(f"Using data file: {data_path}")
df = pd.read_csv(data_path)

# Step 1: Identify categorical and numerical columns
print("Identifying categorical and numerical columns...")
categorical_cols = df.select_dtypes(include=["object"]).columns.tolist()
numerical_cols = df.select_dtypes(include=["number"]).columns.tolist()

# Remove Applicant_ID from features
if "Applicant_ID" in numerical_cols:
    numerical_cols.remove("Applicant_ID")

# Step 2: Handle Missing Values
print("Handling missing values...")
num_imputer = SimpleImputer(strategy="mean")
df[numerical_cols] = num_imputer.fit_transform(df[numerical_cols])

cat_imputer = SimpleImputer(strategy="most_frequent")
df[categorical_cols] = cat_imputer.fit_transform(df[categorical_cols])

# Remove Applicant_ID
df = df.drop("Applicant_ID", axis=1)

# Step 3: Encoding
print("Encoding features...")

# LabelEncoder for Education_Level and Loan_Approved
education_encoder = LabelEncoder()
df["Education_Level"] = education_encoder.fit_transform(df["Education_Level"])

# Encode target variable
loan_encoder = LabelEncoder()
df["Loan_Approved"] = loan_encoder.fit_transform(df["Loan_Approved"])

# OneHotEncoder for categorical features
categorical_features = ["Employment_Status", "Marital_Status", "Loan_Purpose", 
                       "Property_Area", "Gender", "Employer_Category"]
ohe = OneHotEncoder(drop="first", sparse_output=False, handle_unknown="ignore")
encoded_array = ohe.fit_transform(df[categorical_features])
encoded_df = pd.DataFrame(encoded_array, 
                         columns=ohe.get_feature_names_out(categorical_features), 
                         index=df.index)

df = pd.concat([df.drop(columns=categorical_features), encoded_df], axis=1)

# Step 4: Feature Engineering
print("Feature engineering...")
df["DTI_Ratio_sq"] = df["DTI_Ratio"] ** 2
df["Credit_Score_sq"] = df["Credit_Score"] ** 2

# Prepare features and target
X = df.drop(columns=["Loan_Approved", "Credit_Score", "DTI_Ratio"])
y = df["Loan_Approved"]

# Step 5: Train-Test Split
print("Splitting data...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 6: Feature Scaling
print("Scaling features...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Step 7: Train Naive Bayes Model
print("Training Naive Bayes model...")
model = GaussianNB()
model.fit(X_train_scaled, y_train)

# Evaluate the model
y_pred = model.predict(X_test_scaled)
print("\n=== Model Performance ===")
print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
print(f"Precision: {precision_score(y_test, y_pred):.4f}")
print(f"Recall: {recall_score(y_test, y_pred):.4f}")
print(f"F1 Score: {f1_score(y_test, y_pred):.4f}")

# Step 8: Save Model and Encoders
print("\nSaving model and encoders...")

# Save the trained model
model_path = os.path.join(MODELS_DIR, 'loan_approval_model.pkl')
with open(model_path, 'wb') as f:
    pickle.dump(model, f)
print(f"Model saved to: {model_path}")

# Save the scaler
scaler_path = os.path.join(MODELS_DIR, 'scaler.pkl')
with open(scaler_path, 'wb') as f:
    pickle.dump(scaler, f)
print(f"Scaler saved to: {scaler_path}")

# Save the OneHotEncoder
ohe_path = os.path.join(MODELS_DIR, 'one_hot_encoder.pkl')
with open(ohe_path, 'wb') as f:
    pickle.dump(ohe, f)
print(f"OneHotEncoder saved to: {ohe_path}")

# Save the LabelEncoder for Education_Level
education_encoder_path = os.path.join(MODELS_DIR, 'education_encoder.pkl')
with open(education_encoder_path, 'wb') as f:
    pickle.dump(education_encoder, f)
print(f"Education Encoder saved to: {education_encoder_path}")

# Save feature names for reference
feature_names_path = os.path.join(MODELS_DIR, 'feature_names.pkl')
with open(feature_names_path, 'wb') as f:
    pickle.dump(list(X.columns), f)
print(f"Feature names saved to: {feature_names_path}")

# Save categorical mapping for reference
categorical_mapping = {
    'categorical_features': categorical_features,
    'ohe_feature_names': list(ohe.get_feature_names_out(categorical_features))
}
mapping_path = os.path.join(MODELS_DIR, 'categorical_mapping.pkl')
with open(mapping_path, 'wb') as f:
    pickle.dump(categorical_mapping, f)
print(f"Categorical mapping saved to: {mapping_path}")

print("\n=== Model Training Complete ===")
print("All files have been saved to the 'models' directory.")
print("You can now run the Flask app with: python app.py")
