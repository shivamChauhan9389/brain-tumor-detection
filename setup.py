#!/usr/bin/env python3
"""
Setup script for Brain Tumor Detection project
"""

import os
import sys
import subprocess

def install_requirements():
    """Install required packages"""
    print("Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Requirements installed successfully!")
    except subprocess.CalledProcessError:
        print("✗ Failed to install requirements")
        return False
    return True

def check_dataset():
    """Check if dataset exists"""
    print("Checking dataset...")
    if os.path.exists("archive/Training") and os.path.exists("archive/Testing"):
        print("✓ Dataset found!")
        return True
    else:
        print("✗ Dataset not found. Please ensure the 'archive' folder contains Training and Testing directories.")
        return False

def check_python_version():
    """Check Python version"""
    print("Checking Python version...")
    if sys.version_info >= (3, 7):
        print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor} is supported!")
        return True
    else:
        print(f"✗ Python {sys.version_info.major}.{sys.version_info.minor} is not supported. Please use Python 3.7 or higher.")
        return False

def main():
    """Main setup function"""
    print("=== Brain Tumor Detection Setup ===\n")
    
    # Check Python version
    if not check_python_version():
        return
    
    # Install requirements
    if not install_requirements():
        return
    
    # Check dataset
    if not check_dataset():
        return
    
    print("\n=== Setup Complete ===")
    print("You can now run the Jupyter notebook:")
    print("jupyter notebook braintumour.ipynb")

if __name__ == "__main__":
    main()