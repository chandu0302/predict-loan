#!/usr/bin/env python
"""
Setup verification script for Loan Approval Prediction System
Checks all dependencies and model files before running the app
"""

import sys
import os
from pathlib import Path
import subprocess

# Color codes for terminal output
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

def print_header():
    """Print welcome header"""
    print(f"\n{Colors.BLUE}{Colors.BOLD}")
    print("=" * 60)
    print("Loan Predict - Loan Approval Prediction System")
    print("Setup Verification Script")
    print("=" * 60)
    print(f"{Colors.RESET}\n")

def check_python_version():
    """Check if Python version is 3.8 or higher"""
    print(f"{Colors.BOLD}1. Checking Python Version...{Colors.RESET}")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"   {Colors.GREEN}✓ Python {version.major}.{version.minor}.{version.micro} - OK{Colors.RESET}")
        return True
    else:
        print(f"   {Colors.RED}✗ Python version must be 3.8 or higher (found {version.major}.{version.minor}){Colors.RESET}")
        return False

def check_required_packages():
    """Check if all required packages are installed"""
    print(f"\n{Colors.BOLD}2. Checking Required Packages...{Colors.RESET}")
    
    required_packages = {
        'flask': 'Flask',
        'pandas': 'pandas',
        'numpy': 'numpy',
        'sklearn': 'scikit-learn'
    }
    
    all_installed = True
    for package, display_name in required_packages.items():
        try:
            __import__(package)
            print(f"   {Colors.GREEN}✓ {display_name} - Installed{Colors.RESET}")
        except ImportError:
            print(f"   {Colors.RED}✗ {display_name} - NOT INSTALLED{Colors.RESET}")
            all_installed = False
    
    if not all_installed:
        print(f"\n   {Colors.YELLOW}To install missing packages, run:{Colors.RESET}")
        print(f"   pip install -r requirements.txt")
    
    return all_installed

def check_project_structure():
    """Check if project structure is correct"""
    print(f"\n{Colors.BOLD}3. Checking Project Structure...{Colors.RESET}")
    
    base_dir = Path(__file__).resolve().parent
    required_dirs = ['templates', 'static', 'models']
    required_files = ['app.py', 'train_model.py', 'requirements.txt', 'config.py']
    
    structure_ok = True
    
    # Check directories
    for dir_name in required_dirs:
        dir_path = base_dir / dir_name
        if dir_path.is_dir():
            print(f"   {Colors.GREEN}✓ Directory '{dir_name}/' - Found{Colors.RESET}")
        else:
            if dir_name == 'models':
                print(f"   {Colors.YELLOW}⚠ Directory '{dir_name}/' - Not found (will be created after training){Colors.RESET}")
            else:
                print(f"   {Colors.RED}✗ Directory '{dir_name}/' - NOT FOUND{Colors.RESET}")
                structure_ok = False
    
    # Check files
    for file_name in required_files:
        file_path = base_dir / file_name
        if file_path.is_file():
            print(f"   {Colors.GREEN}✓ File '{file_name}' - Found{Colors.RESET}")
        else:
            print(f"   {Colors.RED}✗ File '{file_name}' - NOT FOUND{Colors.RESET}")
            structure_ok = False
    
    # Check required template and static files
    template_files = ['templates/index.html']
    static_files = ['static/style.css', 'static/script.js']
    
    for file_name in template_files + static_files:
        file_path = base_dir / file_name
        if file_path.is_file():
            print(f"   {Colors.GREEN}✓ File '{file_name}' - Found{Colors.RESET}")
        else:
            print(f"   {Colors.RED}✗ File '{file_name}' - NOT FOUND{Colors.RESET}")
            structure_ok = False
    
    return structure_ok

def check_model_files():
    """Check if model files exist"""
    print(f"\n{Colors.BOLD}4. Checking Model Files...{Colors.RESET}")
    
    base_dir = Path(__file__).resolve().parent
    models_dir = base_dir / 'models'
    
    required_model_files = [
        'loan_approval_model.pkl',
        'scaler.pkl',
        'one_hot_encoder.pkl',
        'education_encoder.pkl',
        'feature_names.pkl',
        'categorical_mapping.pkl'
    ]
    
    if not models_dir.exists():
        print(f"   {Colors.YELLOW}⚠ Models directory not found{Colors.RESET}")
        print(f"   {Colors.YELLOW}This is normal if you haven't trained the model yet.{Colors.RESET}")
        return False
    
    models_ok = True
    for model_file in required_model_files:
        model_path = models_dir / model_file
        if model_path.is_file():
            file_size = model_path.stat().st_size / 1024  # KB
            print(f"   {Colors.GREEN}✓ {model_file} - Found ({file_size:.1f} KB){Colors.RESET}")
        else:
            print(f"   {Colors.YELLOW}⚠ {model_file} - Not found{Colors.RESET}")
            models_ok = False
    
    if not models_ok:
        print(f"\n   {Colors.YELLOW}To train the model, run:{Colors.RESET}")
        print(f"   python train_model.py")
    
    return models_ok

def check_port_availability():
    """Check if port 5000 is available"""
    print(f"\n{Colors.BOLD}5. Checking Port Availability...{Colors.RESET}")
    
    try:
        import socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('127.0.0.1', 5000))
        sock.close()
        
        if result == 0:
            print(f"   {Colors.YELLOW}⚠ Port 5000 is already in use{Colors.RESET}")
            print(f"   {Colors.YELLOW}You can change the port in app.py or use: python app.py --port 5001{Colors.RESET}")
            return False
        else:
            print(f"   {Colors.GREEN}✓ Port 5000 is available{Colors.RESET}")
            return True
    except Exception as e:
        print(f"   {Colors.YELLOW}⚠ Could not check port (Error: {e}){Colors.RESET}")
        return None

def print_next_steps(all_ok, models_exist):
    """Print next steps"""
    print(f"\n{Colors.BLUE}{Colors.BOLD}")
    print("=" * 60)
    print("Next Steps")
    print("=" * 60)
    print(f"{Colors.RESET}\n")
    
    if not all_ok:
        print(f"{Colors.RED}Please fix the issues above before proceeding.{Colors.RESET}\n")
    elif not models_exist:
        print(f"{Colors.YELLOW}To train the model and start the application:{Colors.RESET}\n")
        print(f"   1. Run: {Colors.BOLD}python train_model.py{Colors.RESET}")
        print(f"   2. Run: {Colors.BOLD}python app.py{Colors.RESET}")
        print(f"   3. Open: {Colors.BOLD}http://localhost:5000{Colors.RESET}\n")
    else:
        print(f"{Colors.GREEN}Everything looks good! You can start the application:{Colors.RESET}\n")
        print(f"   Run: {Colors.BOLD}python app.py{Colors.RESET}")
        print(f"   Then open: {Colors.BOLD}http://localhost:5000{Colors.RESET}\n")

def main():
    """Main verification function"""
    print_header()
    
    # Run all checks
    python_ok = check_python_version()
    packages_ok = check_required_packages()
    structure_ok = check_project_structure()
    models_exist = check_model_files()
    port_ok = check_port_availability()
    
    # Determine overall status
    all_ok = python_ok and packages_ok and structure_ok
    
    print(f"\n{Colors.BLUE}{Colors.BOLD}")
    print("=" * 60)
    print("Verification Summary")
    print("=" * 60)
    print(f"{Colors.RESET}\n")
    
    print(f"Python Version:     {Colors.GREEN if python_ok else Colors.RED}{'✓' if python_ok else '✗'}{Colors.RESET}")
    print(f"Required Packages:  {Colors.GREEN if packages_ok else Colors.RED}{'✓' if packages_ok else '✗'}{Colors.RESET}")
    print(f"Project Structure:  {Colors.GREEN if structure_ok else Colors.RED}{'✓' if structure_ok else '✗'}{Colors.RESET}")
    print(f"Model Files:        {Colors.GREEN if models_exist else Colors.YELLOW}{'✓ Present' if models_exist else '⚠ Not trained yet'}{Colors.RESET}")
    print(f"Port Availability:  {Colors.GREEN if port_ok else Colors.YELLOW if port_ok is None else Colors.RED}{'✓' if port_ok else '⚠' if port_ok is None else '✗'}{Colors.RESET}")
    
    # Print next steps
    print_next_steps(all_ok, models_exist)

if __name__ == '__main__':
    main()
