"""
Banking Fraud Detection System
Real-time fraud detection with explainable AI
"""

__version__ = "1.0.0"
__author__ = "Data Science Team"

from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data"
MODELS_DIR = PROJECT_ROOT / "models"
SRC_DIR = PROJECT_ROOT / "src"

# Ensure directories exist
DATA_DIR.mkdir(exist_ok=True)
MODELS_DIR.mkdir(exist_ok=True)
SRC_DIR.mkdir(exist_ok=True)