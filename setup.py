#!/usr/bin/env python
"""
Setup script for Banking Fraud Detection System
Automatically runs all initialization steps
"""

import os
import sys
import subprocess
from pathlib import Path

def run_command(cmd, description):
    """Run a shell command and report status"""
    print(f"\n{'='*60}")
    print(f"⏳ {description}")
    print(f"{'='*60}")
    
    try:
        result = subprocess.run(cmd, shell=True, capture_output=False, text=True)
        if result.returncode == 0:
            print(f"✅ {description} - SUCCESS")
            return True
        else:
            print(f"❌ {description} - FAILED")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def main():
    """Run all setup steps"""
    print("\n" + "="*60)
    print("🏦 Banking Fraud Detection System - Setup")
    print("="*60)
    
    steps = [
        ("pip install -r requirements.txt", "Installing dependencies"),
        ("python src/data_generator.py", "Generating transaction data"),
        ("python src/preprocessing.py", "Preprocessing data"),
        ("python src/train_model.py", "Training ML models"),
    ]
    
    successful = 0
    failed = 0
    
    for cmd, description in steps:
        if run_command(cmd, description):
            successful += 1
        else:
            failed += 1
    
    # Summary
    print(f"\n{'='*60}")
    print(f"📊 Setup Summary")
    print(f"{'='*60}")
    print(f"✅ Successful: {successful}/{len(steps)}")
    print(f"❌ Failed: {failed}/{len(steps)}")
    
    if failed == 0:
        print("\n" + "🎉 " * 10)
        print("Setup Complete! Your system is ready to use.")
        print("🎉 " * 10)
        
        print("\n📚 Next Steps:")
        print("───────────────")
        print("1. View Dashboard:")
        print("   $ streamlit run src/dashboard.py")
        print("\n2. Start API Server:")
        print("   $ python src/api.py")
        print("\n3. Test API:")
        print("   $ python src/test_api.py")
        print("\n📖 Read QUICKSTART.md for detailed instructions")
        return 0
    else:
        print("\n⚠️  Some setup steps failed.")
        print("Please check the error messages above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())