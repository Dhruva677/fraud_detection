"""
Configuration file for the Banking Fraud Detection System
"""

# Data Generation Settings
DATA_GENERATION = {
    'num_transactions': 1000,
    'num_users': 1000,
    'fraud_rate': 0.05,  # 5% fraud
    'normal_amount_range': (10, 500),
    'fraud_amount_range': (1000, 10000),
    'db_path': 'data/transactions.db'
}

# Preprocessing Settings
PREPROCESSING = {
    'output_csv': 'data/preprocessed_transactions.csv',
    'test_split': 0.2,
    'random_state': 42
}

# Model Training Settings
MODEL_TRAINING = {
    'xgboost': {
        'n_estimators': 100,
        'learning_rate': 0.1,
        'max_depth': 5,
        'random_state': 42
    },
    'isolation_forest': {
        'contamination': 0.05,
        'random_state': 42,
        'n_estimators': 100
    },
    'model_output_dir': 'models'
}

# API Settings
API = {
    'host': '0.0.0.0',
    'port': 5000,
    'debug': True,
    'model_path_xgb': 'models/xgb_model.pkl',
    'model_path_iso': 'models/iso_model.pkl',
    'data_path_train': 'data/preprocessed_transactions.csv'
}

# Dashboard Settings
DASHBOARD = {
    'port': 8501,
    'theme': 'light'
}

# Feature Names for Models
FEATURE_NAMES = [
    'amount_normalized',
    'merchant_encoded',
    'location_encoded',
    'time_of_day',
    'transaction_count',
    'avg_amount',
    'std_amount'
]

# SHAP/LIME Settings
EXPLAINABILITY = {
    'shap_sample_size': 100,
    'lime_num_features': 7,
    'lime_num_samples': 1000
}