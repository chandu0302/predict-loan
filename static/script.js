/**
 * Loan Predict Loan Approval System - Frontend JavaScript
 * Handles form validation, submission, and result display
 */

// ============================================
// Form Validation and Submission
// ============================================

document.addEventListener('DOMContentLoaded', function() {
    const loanForm = document.getElementById('loanForm');
    const submitBtn = document.getElementById('submitBtn');
    const resultCard = document.getElementById('resultCard');
    const errorCard = document.getElementById('errorCard');

    // Form submission handler
    loanForm.addEventListener('submit', async function(e) {
        e.preventDefault();

        // Clear previous results
        resultCard.style.display = 'none';
        errorCard.style.display = 'none';

        // Validate form
        if (!validateForm()) {
            return;
        }

        // Collect form data
        const formData = collectFormData();

        // Submit prediction request
        await submitPrediction(formData);
    });

    // Form reset handler
    loanForm.addEventListener('reset', function() {
        resultCard.style.display = 'none';
        errorCard.style.display = 'none';
        clearErrorMessages();
    });
});

/**
 * Validates all form fields
 * @returns {boolean} True if all validations pass
 */
function validateForm() {
    const form = document.getElementById('loanForm');
    const inputs = form.querySelectorAll('input, select');
    let isValid = true;

    // Clear previous error messages
    clearErrorMessages();

    inputs.forEach(input => {
        // Check if field is empty
        if (!input.value || input.value.trim() === '') {
            showError(input, 'This field is required');
            isValid = false;
            return;
        }

        // Validate based on input type
        if (input.type === 'number') {
            const value = parseFloat(input.value);

            // Check if it's a valid number
            if (isNaN(value)) {
                showError(input, 'Please enter a valid number');
                isValid = false;
                return;
            }

            // Specific validations for different fields
            const fieldName = input.name;

            // Age should be between 18 and 100
            if (fieldName === 'Age') {
                if (value < 18 || value > 100) {
                    showError(input, 'Age must be between 18 and 100');
                    isValid = false;
                }
            }

            // Credit Score should be between 300 and 850
            if (fieldName === 'Credit_Score') {
                if (value < 300 || value > 850) {
                    showError(input, 'Credit Score must be between 300 and 850');
                    isValid = false;
                }
            }

            // DTI Ratio should be between 0 and 1
            if (fieldName === 'DTI_Ratio') {
                if (value < 0 || value > 1) {
                    showError(input, 'DTI Ratio must be between 0 and 1');
                    isValid = false;
                }
            }

            // Income and amounts should be positive
            if (['Applicant_Income', 'Coapplicant_Income', 'Loan_Amount', 
                 'Savings', 'Collateral_Value'].includes(fieldName)) {
                if (value < 0) {
                    showError(input, 'This value cannot be negative');
                    isValid = false;
                }
            }

            // Loan Term should be positive
            if (fieldName === 'Loan_Term') {
                if (value < 1) {
                    showError(input, 'Loan Term must be at least 1 month');
                    isValid = false;
                }
            }

            // Dependents and Existing Loans should be non-negative integers
            if (['Dependents', 'Existing_Loans'].includes(fieldName)) {
                if (value < 0 || !Number.isInteger(value)) {
                    showError(input, 'This must be a non-negative whole number');
                    isValid = false;
                }
            }
        }

        // Select fields validation
        if (input.tagName === 'SELECT') {
            if (!input.value) {
                showError(input, 'Please select an option');
                isValid = false;
            }
        }
    });

    return isValid;
}

/**
 * Shows error message for a form field
 * @param {HTMLElement} input - The input element
 * @param {string} message - Error message to display
 */
function showError(input, message) {
    input.classList.add('is-invalid');
    const errorElement = input.parentElement.querySelector('.error-message');
    if (errorElement) {
        errorElement.textContent = message;
        errorElement.style.display = 'block';
    }
}

/**
 * Clears all error messages from the form
 */
function clearErrorMessages() {
    const errorMessages = document.querySelectorAll('.error-message');
    const inputs = document.querySelectorAll('input, select');

    errorMessages.forEach(msg => {
        msg.textContent = '';
        msg.style.display = 'none';
    });

    inputs.forEach(input => {
        input.classList.remove('is-invalid');
    });
}

/**
 * Collects all form data into a single object
 * @returns {Object} Form data
 */
function collectFormData() {
    const form = document.getElementById('loanForm');
    const formData = new FormData(form);
    const data = {};

    formData.forEach((value, key) => {
        data[key] = value;
    });

    return data;
}

/**
 * Submits prediction request to the backend
 * @param {Object} formData - Form data to send
 */
async function submitPrediction(formData) {
    const submitBtn = document.getElementById('submitBtn');
    const resultCard = document.getElementById('resultCard');
    const errorCard = document.getElementById('errorCard');

    try {
        // Show loading state
        submitBtn.disabled = true;
        submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Processing...';
        resultCard.style.display = 'block';
        resultCard.querySelector('.result-header').innerHTML = 
            '<i class="fas fa-spinner fa-spin"></i> Processing your application...';

        // Send request to backend
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });

        const result = await response.json();

        // Handle response
        if (result.success) {
            displayPredictionResult(result);
            errorCard.style.display = 'none';
        } else {
            displayError(result.error);
            resultCard.style.display = 'none';
        }

    } catch (error) {
        console.error('Error:', error);
        displayError('An unexpected error occurred. Please try again.');
        resultCard.style.display = 'none';
    } finally {
        // Restore button state
        submitBtn.disabled = false;
        submitBtn.innerHTML = '<i class="fas fa-check-circle"></i> Get Prediction';
    }
}

/**
 * Displays the prediction result
 * @param {Object} result - Prediction result from backend
 */
function displayPredictionResult(result) {
    const resultCard = document.getElementById('resultCard');
    const resultStatus = resultCard.querySelector('.result-status');
    const predictionResult = document.getElementById('predictionResult');
    const confidenceValue = document.getElementById('confidenceValue');
    const resultHeader = document.getElementById('resultHeader');
    const resultDetails = resultCard.querySelector('.result-details');

    // Update header and styling based on approval status
    if (result.approved) {
        resultHeader.style.background = 'linear-gradient(135deg, #27ae60 0%, #229954 100%)';
        resultHeader.innerHTML = '<i class="fas fa-check-circle"></i> Decision Made!';
        resultStatus.className = 'result-status approved';
        resultCard.className = 'result-card shadow approved';
    } else {
        resultHeader.style.background = 'linear-gradient(135deg, #e74c3c 0%, #c0392b 100%)';
        resultHeader.innerHTML = '<i class="fas fa-times-circle"></i> Decision Made!';
        resultStatus.className = 'result-status rejected';
        resultCard.className = 'result-card shadow rejected';
    }

    // Update status display with main message
    resultStatus.innerHTML = `
        <div class="result-main-message">${result.prediction}</div>
        ${result.message ? `<div class="result-secondary-message">${result.message}</div>` : ''}
        ${result.rejection_reason ? `<div class="result-rejection-reason">${result.rejection_reason}</div>` : ''}
    `;

    // Update details section
    resultDetails.innerHTML = `
        <div class="detail-item">
            <span class="detail-label">Loan Decision:</span>
            <span class="detail-value">${result.decision}</span>
        </div>
        <div class="detail-item">
            <span class="detail-label">Confidence:</span>
            <span class="detail-value">${result.confidence}</span>
        </div>
    `;

    // Show result card with animation
    resultCard.style.display = 'block';
    resultCard.classList.add('animate__animated', 'animate__slideInUp');
    resultCard.scrollIntoView({ behavior: 'smooth', block: 'start' });

    // Add smooth transition effect
    setTimeout(() => {
        resultCard.style.opacity = '1';
        resultCard.style.transform = 'translateY(0)';
    }, 100);
}

/**
 * Displays error message
 * @param {string} message - Error message to display
 */
function displayError(message) {
    const errorCard = document.getElementById('errorCard');
    const errorMessage = document.getElementById('errorMessage');

    errorMessage.textContent = message;
    errorCard.style.display = 'block';
}

/**
 * Format currency values with thousand separators
 * @param {number} value - Value to format
 * @returns {string} Formatted currency string
 */
function formatCurrency(value) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD',
        minimumFractionDigits: 0,
        maximumFractionDigits: 0
    }).format(value);
}

/**
 * Add event listeners for real-time validation
 */
document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('loanForm');
    const inputs = form.querySelectorAll('input, select');

    inputs.forEach(input => {
        // Remove error on input change
        input.addEventListener('change', function() {
            if (this.classList.contains('is-invalid')) {
                this.classList.remove('is-invalid');
                const errorElement = this.parentElement.querySelector('.error-message');
                if (errorElement) {
                    errorElement.textContent = '';
                    errorElement.style.display = 'none';
                }
            }
        });

        // Provide real-time feedback for number inputs
        if (this.type === 'number') {
            input.addEventListener('input', function() {
                // Remove non-numeric characters for currency and percentage fields
                if (this.name.includes('Income') || this.name.includes('Amount') || 
                    this.name.includes('Savings') || this.name.includes('Collateral')) {
                    // Allow decimal numbers
                    if (!/^\d*\.?\d*$/.test(this.value)) {
                        this.value = this.value.replace(/[^\d.]/g, '');
                    }
                }
            });
        }
    });
});

/**
 * Add keyboard support for form submission
 */
document.addEventListener('DOMContentLoaded', function() {
    const loanForm = document.getElementById('loanForm');
    
    loanForm.addEventListener('keypress', function(e) {
        // Submit form on Enter key if in a form field
        if (e.key === 'Enter' && e.ctrlKey) {
            loanForm.dispatchEvent(new Event('submit'));
        }
    });
});

/**
 * Add tooltips for form fields (if Bootstrap tooltips are available)
 */
document.addEventListener('DOMContentLoaded', function() {
    // Initialize Bootstrap tooltips if Bootstrap is available
    if (typeof bootstrap !== 'undefined') {
        const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
        tooltipTriggerList.map(function(tooltipTriggerEl) {
            return new bootstrap.Tooltip(tooltipTriggerEl);
        });
    }
});

/**
 * Add form autofill support for testing
 */
function fillTestData() {
    document.getElementById('applicant_income').value = '50000';
    document.getElementById('coapplicant_income').value = '30000';
    document.getElementById('age').value = '35';
    document.getElementById('gender').value = 'Male';
    document.getElementById('marital_status').value = 'Married';
    document.getElementById('education_level').value = 'Graduate';
    document.getElementById('employment_status').value = 'Salaried';
    document.getElementById('employer_category').value = 'Private';
    document.getElementById('loan_purpose').value = 'Home';
    document.getElementById('property_area').value = 'Urban';
    document.getElementById('loan_amount').value = '200000';
    document.getElementById('loan_term').value = '360';
    document.getElementById('credit_score').value = '700';
    document.getElementById('dti_ratio').value = '0.35';
    document.getElementById('savings').value = '50000';
    document.getElementById('collateral_value').value = '300000';
    document.getElementById('existing_loans').value = '1';
    document.getElementById('dependents').value = '2';
}

// Uncomment the line below to auto-fill test data on page load (for testing)
// document.addEventListener('DOMContentLoaded', fillTestData);
