# QUICK START GUIDE - Loan Predict Loan Approval Prediction System

## 🚀 5-Minute Quick Start

### For Windows Users:

1. **Open Command Prompt** (Windows + R, type `cmd`, press Enter)

2. **Navigate to the project:**
   ```bash
   cd C:\Users\chandu\Desktop\roap\loan_approval_app
   ```

3. **Run the application:**
   ```bash
   run_windows.bat
   ```

   This will automatically:
   - Install dependencies
   - Train the model (if not already trained)
   - Start the Flask server

4. **Open your browser:**
   ```
   http://localhost:5000
   ```

---

### For Mac/Linux Users:

1. **Open Terminal**

2. **Navigate to the project:**
   ```bash
   cd ~/Desktop/roap/loan_approval_app
   ```

3. **Make the script executable:**
   ```bash
   chmod +x run_linux.sh
   ```

4. **Run the application:**
   ```bash
   ./run_linux.sh
   ```

5. **Open your browser:**
   ```
   http://localhost:5000
   ```

---

## 🔧 Manual Setup (If Batch Scripts Don't Work)

### Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Train the Machine Learning Model

```bash
python train_model.py
```

**Expected Output:**
```
Loading data...
Identifying categorical and numerical columns...
Handling missing values...
...
=== Model Performance ===
Accuracy: 0.7982
Precision: 0.8234
Recall: 0.7156
F1 Score: 0.7666

Saving model and encoders...
✓ All models loaded successfully!
```

### Step 3: Start the Flask Application

```bash
python app.py
```

**Expected Output:**
```
Loading model and encoders...
✓ All models loaded successfully!
Starting Flask app...

 * Running on http://0.0.0.0:5000
 * Press CTRL+C to quit
```

### Step 4: Open in Browser

Navigate to: `http://localhost:5000`

---

## 📋 System Requirements

- **Python**: 3.8 or higher
- **RAM**: 500 MB minimum
- **Disk Space**: 500 MB
- **Browser**: Any modern browser (Chrome, Firefox, Safari, Edge)
- **Port 5000**: Must be available (or change in `app.py`)

---

## 🎯 Testing the Application

### Test Data (Copy & Paste):

Fill the form with these values for a typical approval:
```
Applicant Income: 50000
Coapplicant Income: 30000
Age: 35
Gender: Male
Marital Status: Married
Education Level: Graduate
Employment Status: Salaried
Employer Category: Private
Loan Purpose: Home
Property Area: Urban
Loan Amount: 200000
Loan Term: 360
Credit Score: 700
DTI Ratio: 0.35
Savings: 50000
Collateral Value: 300000
Existing Loans: 1
Dependents: 2
```

Expected Result: **APPROVED** ✓ (High Confidence)

---

## ✅ Verification Checklist

Before running, verify:

- [ ] Python 3.8+ installed: `python --version`
- [ ] Project folder exists: `loan_approval_app/`
- [ ] Files present: `app.py`, `train_model.py`, `templates/index.html`, `static/`
- [ ] CSV file present: `loan_approval_data.csv`
- [ ] Port 5000 is free

Run the verification script:
```bash
python setup_check.py
```

---

## 🐛 Common Issues & Solutions

### Issue: "ModuleNotFoundError: No module named 'flask'"

**Solution:**
```bash
pip install -r requirements.txt
```

---

### Issue: "loan_approval_data.csv not found"

**Solution:**
- Ensure the CSV file is in the `loan_approval_app/` directory
- Verify file name is exactly: `loan_approval_data.csv`
- Check that the file is in the same directory as `app.py`

---

### Issue: "Port 5000 is already in use"

**Solution (Option 1):**
```bash
# Find and kill the process using port 5000
# Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Mac/Linux:
lsof -i :5000
kill -9 <PID>
```

**Solution (Option 2):**
Edit `app.py` and change the last line:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change to 5001
```

---

### Issue: Form won't submit / No prediction appears

**Solution:**
1. Open browser console (F12 key)
2. Check for JavaScript errors (red text in console)
3. Clear browser cache (Ctrl+Shift+Delete)
4. Restart the Flask server

---

### Issue: Model training fails with "insufficient memory"

**Solution:**
- Close other applications
- Increase virtual memory
- Use a machine with more RAM

---

## 📚 File Structure Reference

```
loan_approval_app/
├── app.py                    # Main Flask application
├── train_model.py            # Model training script
├── config.py                 # Configuration settings
├── setup_check.py            # Verification script
├── loan_approval_data.csv    # Training data
├── requirements.txt          # Python dependencies
├── requirements_dev.txt      # Development dependencies
├── run_windows.bat           # Windows startup script
├── run_linux.sh              # Linux/Mac startup script
├── README.md                 # Comprehensive documentation
├── QUICKSTART.md             # This file
├── templates/
│   └── index.html            # Frontend form
├── static/
│   ├── style.css             # Styling
│   └── script.js             # Client-side logic
└── models/                   # Generated after training
    ├── loan_approval_model.pkl
    ├── scaler.pkl
    ├── one_hot_encoder.pkl
    ├── education_encoder.pkl
    ├── feature_names.pkl
    └── categorical_mapping.pkl
```

---

## 🌐 Accessing the Application

### Local Access:
```
http://localhost:5000
http://127.0.0.1:5000
```

### From Other Machines (Same Network):
```
http://<your-computer-ip>:5000
```

Find your IP address:
- **Windows:** `ipconfig` (look for IPv4 Address)
- **Mac/Linux:** `ifconfig` (look for inet)

---

## 📞 Getting Help

If you encounter issues:

1. **Check the logs:**
   - Terminal output shows detailed error messages
   - Check `logs/app.log` (if exists)

2. **Verify setup:**
   ```bash
   python setup_check.py
   ```

3. **Read documentation:**
   - README.md - Complete documentation
   - Code comments in Python files

4. **Debug mode:**
   - F12 in browser for frontend issues
   - Terminal shows backend errors

---

## 🎓 Learning Next Steps

1. **Modify the form:**
   - Edit `templates/index.html` to add/remove fields
   - Update validation in `static/script.js`

2. **Change the ML model:**
   - Edit `train_model.py` to try different algorithms
   - Re-run `python train_model.py`

3. **Improve accuracy:**
   - Collect more training data
   - Try feature engineering
   - Use hyperparameter tuning

4. **Deploy online:**
   - Use Heroku, AWS, or Google Cloud
   - Follow deployment guides in README.md

---

## ⚠️ Important Notes

- **First run will take longer:** Model training takes 30-60 seconds
- **Changes to form:** Restart Flask after HTML changes
- **Model updates:** Must re-run `train_model.py` to update model
- **Port conflict:** Change port in `app.py` if 5000 is busy
- **Production:** Use Gunicorn instead of Flask debug server

---

## 🎉 You're Ready!

Your Loan Approval Prediction System is ready to use. Follow the quick start steps above, and you'll have the application running in under 5 minutes.

**Happy coding! 🚀**

---

*Last Updated: May 2026*
*Version: 1.0.0*
