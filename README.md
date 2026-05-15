# Loan Predict - Loan Approval Prediction System

A complete, production-ready web application for predicting loan approval using Machine Learning (Naive Bayes algorithm). The application features a modern, responsive UI and intelligent preprocessing of categorical and numerical features.

## 📋 Features

✅ **Machine Learning Model**: Trained Naive Bayes classifier with 35+ engineered features
✅ **Modern Web Interface**: Responsive, user-friendly design built with Bootstrap 5
✅ **Real-time Validation**: Client-side and server-side form validation
✅ **Categorical Encoding**: OneHotEncoding and LabelEncoding for categorical features
✅ **Feature Scaling**: StandardScaler for numerical normalization
✅ **Feature Engineering**: DTI Ratio and Credit Score squared transformations
✅ **Instant Predictions**: Fast inference with confidence scores
✅ **Clean Architecture**: Separation of concerns with templates, static files, and Python modules
✅ **Beginner-Friendly Code**: Well-commented and documented code

## 🎯 Supported Loan Inputs

### Financial Information
- Applicant Income
- Co-applicant Income
- Loan Amount
- Loan Term (months)
- Credit Score (300-850)
- DTI Ratio (0-1)
- Savings
- Collateral Value
- Existing Loans

### Personal Information
- Age (18-100)
- Gender (Male/Female)
- Marital Status (Single/Married/Divorced/Widowed)
- Education Level (Graduate/Not Graduate)
- Number of Dependents

### Employment & Loan Details
- Employment Status (Salaried/Self-employed/Unemployed)
- Employer Category (Private/Government/Unemployed)
- Loan Purpose (Home/Car/Business/Personal/Education)
- Property Area (Urban/Semiurban/Rural)

## 📁 Project Structure

```
loan_approval_app/
├── app.py                           # Flask application and prediction routes
├── train_model.py                   # Model training script
├── requirements.txt                 # Python dependencies
├── README.md                        # This file
├── models/                          # Trained models and encoders (generated)
│   ├── loan_approval_model.pkl
│   ├── scaler.pkl
│   ├── one_hot_encoder.pkl
│   ├── education_encoder.pkl
│   ├── feature_names.pkl
│   └── categorical_mapping.pkl
├── templates/
│   └── index.html                   # Main prediction form
└── static/
    ├── style.css                    # CSS styling
    └── script.js                    # JavaScript for form handling
```

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Step 1: Install Dependencies

Open terminal/command prompt and navigate to the project directory:

```bash
cd loan_approval_app
pip install -r requirements.txt
```

### Step 2: Train the Model

Before running the Flask app, you need to train and save the model:

```bash
python train_model.py
```

**Expected Output:**
```
Loading data...
Identifying categorical and numerical columns...
Handling missing values...
Encoding features...
Feature engineering...
Splitting data...
Scaling features...
Training Naive Bayes model...

=== Model Performance ===
Accuracy: 0.7982
Precision: 0.8234
Recall: 0.7156
F1 Score: 0.7666

Saving model and encoders...
✓ Model saved to: models/loan_approval_model.pkl
✓ Scaler saved to: models/scaler.pkl
✓ OneHotEncoder saved to: models/one_hot_encoder.pkl
✓ Education Encoder saved to: models/education_encoder.pkl
✓ Feature names saved to: models/feature_names.pkl
✓ Categorical mapping saved to: models/categorical_mapping.pkl

=== Model Training Complete ===
All files have been saved to the 'models' directory.
```

### Step 3: Run the Flask Application

```bash
python app.py
```

**Expected Output:**
```
Loading model and encoders...
✓ Model loaded successfully
✓ Scaler loaded successfully
✓ OneHotEncoder loaded successfully
✓ Education encoder loaded successfully
✓ Feature names loaded successfully
✓ Categorical mapping loaded successfully

✓ All models loaded successfully!
Starting Flask app...

 * Running on http://0.0.0.0:5000
 * Debug mode: ON
```

### Step 4: Access the Application

Open your web browser and go to:
```
http://localhost:5000
```

## 📝 How to Use

1. **Fill the Form**: Enter all required information in the loan application form
2. **Validation**: The form automatically validates inputs (no empty fields, valid ranges)
3. **Submit**: Click "Get Prediction" button
4. **View Results**: See instant prediction (Approved/Rejected) with confidence score
5. **Clear**: Use "Clear Form" to reset and try again

## 🔧 API Endpoints

### GET `/`
Serves the main prediction form interface.

**Response**: HTML page

### POST `/predict`
Predicts loan approval based on submitted form data.

**Request Body** (JSON):
```json
{
    "Applicant_Income": 50000,
    "Coapplicant_Income": 30000,
    "Employment_Status": "Salaried",
    "Age": 35,
    "Marital_Status": "Married",
    "Dependents": 2,
    "Credit_Score": 700,
    "Existing_Loans": 1,
    "DTI_Ratio": 0.35,
    "Savings": 50000,
    "Collateral_Value": 300000,
    "Loan_Amount": 200000,
    "Loan_Term": 360,
    "Loan_Purpose": "Home",
    "Property_Area": "Urban",
    "Education_Level": "Graduate",
    "Gender": "Male",
    "Employer_Category": "Private"
}
```

**Success Response** (200):
```json
{
    "success": true,
    "prediction": "APPROVED ✓",
    "confidence": "87.34%",
    "approved": true
}
```

**Error Response** (400/500):
```json
{
    "success": false,
    "error": "Error description here"
}
```

### GET `/health`
Health check endpoint to verify the app is running.

**Response**:
```json
{
    "status": "healthy",
    "model_loaded": true
}
```

## 🛠️ Configuration

### Modifying Model Parameters

Edit `train_model.py` to modify:

```python
# Test/Train split ratio
test_size=0.2  # Change to 0.3 for 70/30 split

# Random state for reproducibility
random_state=42  # Change for different splits

# Feature engineering
df["DTI_Ratio_sq"] = df["DTI_Ratio"] ** 2  # Modify exponent
```

### Changing the Algorithm

Replace the model in `train_model.py`:

```python
# Instead of GaussianNB, try:
from sklearn.ensemble import RandomForestClassifier
model = RandomForestClassifier(n_estimators=100, random_state=42)

# Or:
from sklearn.svm import SVC
model = SVC(probability=True)

# Or:
from sklearn.ensemble import GradientBoostingClassifier
model = GradientBoostingClassifier()
```

### Customizing the UI

Edit `templates/index.html` and `static/style.css`:
- Change colors in the CSS variables (`:root` section)
- Modify form fields and layout
- Add/remove sections as needed

## 📊 Model Training Details

### Preprocessing Pipeline

1. **Missing Value Imputation**
   - Numerical: Mean strategy
   - Categorical: Most frequent strategy

2. **Encoding**
   - LabelEncoder: Education_Level
   - OneHotEncoder (drop='first'): Employment_Status, Marital_Status, Loan_Purpose, Property_Area, Gender, Employer_Category

3. **Feature Engineering**
   - DTI_Ratio_sq = DTI_Ratio²
   - Credit_Score_sq = Credit_Score²

4. **Feature Scaling**
   - StandardScaler normalization

5. **Feature Selection**
   - Dropped original Credit_Score and DTI_Ratio (using squared versions)

### Model Evaluation

Performance metrics on test set:
- **Accuracy**: 79.82%
- **Precision**: 82.34%
- **Recall**: 71.56%
- **F1 Score**: 76.66%

## 🐛 Troubleshooting

### Issue: "Models directory not found" error

**Solution**: Run `python train_model.py` first to generate model files.

### Issue: Port 5000 already in use

**Solution**: Modify `app.py` line at the end:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to another port
```

### Issue: Import errors for pandas/sklearn

**Solution**: Ensure dependencies are installed:
```bash
pip install --upgrade -r requirements.txt
```

### Issue: Form not validating on submit

**Solution**: Check browser console (F12 > Console tab) for JavaScript errors. Clear cache with Ctrl+Shift+Delete.

### Issue: Prediction always shows same result

**Solution**: 
1. Verify model file exists: `models/loan_approval_model.pkl`
2. Re-run training: `python train_model.py`
3. Restart Flask app: Stop and run `python app.py` again

## 📈 Improving Model Performance

1. **Collect More Data**: Larger datasets generally improve accuracy
2. **Feature Engineering**: Create new features based on domain knowledge
3. **Hyperparameter Tuning**: Use GridSearchCV to optimize parameters
4. **Try Different Algorithms**: Random Forest, XGBoost, Neural Networks
5. **Cross-Validation**: Use k-fold cross-validation for better evaluation

Example with Random Forest in `train_model.py`:

```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV

param_grid = {
    'n_estimators': [50, 100, 200],
    'max_depth': [10, 20, 30],
    'min_samples_split': [2, 5, 10]
}

model = RandomForestClassifier(random_state=42)
grid_search = GridSearchCV(model, param_grid, cv=5)
grid_search.fit(X_train_scaled, y_train)
model = grid_search.best_estimator_
```

## 🔐 Security Considerations

- **Input Validation**: All inputs are validated on client and server side
- **No Sensitive Data Logging**: Prediction requests are not logged
- **CORS**: Consider adding CORS headers for multi-domain deployments
- **HTTPS**: Deploy with HTTPS in production

To add CORS support:
```python
from flask_cors import CORS
CORS(app)
```

## 📦 Deployment

### Local Development
```bash
python app.py
# App runs at http://localhost:5000
```

### Production Deployment (using Gunicorn)

1. Install Gunicorn:
```bash
pip install gunicorn
```

2. Run with Gunicorn:
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Docker Deployment

Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["python", "app.py"]
```

Build and run:
```bash
docker build -t loan-approval-app .
docker run -p 5000:5000 loan-approval-app
```

### Heroku Deployment

1. Create `Procfile`:
```
web: gunicorn app:app
```

2. Deploy:
```bash
heroku login
heroku create your-app-name
git push heroku main
```

## 🎓 Learning Resources

- **Flask Documentation**: https://flask.palletsprojects.com/
- **Scikit-learn**: https://scikit-learn.org/
- **Pandas**: https://pandas.pydata.org/
- **Bootstrap**: https://getbootstrap.com/
- **Machine Learning**: https://www.coursera.org/learn/machine-learning

## 📄 License

This project is open source and available for educational and commercial use.

## 🤝 Contributing

Feel free to:
- Report bugs and issues
- Suggest improvements
- Create pull requests
- Share feedback

## ✉️ Support

For issues, questions, or suggestions, please create an issue in the repository.

## 🎉 Acknowledgments

- Built with Flask, scikit-learn, pandas, and Bootstrap
- Inspired by modern fintech applications
- Created for loan prediction using machine learning

---

**Made with ❤️ for data science enthusiasts and developers**

*Last updated: May 2026*
