import pandas as pd
import numpy as np
import shap
import joblib
from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# Load models
xgb_model = joblib.load('models/xgb_model.pkl')
iso_model = joblib.load('models/iso_model.pkl')

# Load training data for SHAP explainer
df_train = pd.read_csv('data/preprocessed_transactions.csv').sample(100)
features = ['amount_normalized', 'merchant_encoded', 'location_encoded', 'time_of_day',
            'transaction_count', 'avg_amount', 'std_amount']
X_train = df_train[features].values

explainer = shap.TreeExplainer(xgb_model)

def preprocess_transaction(transaction):
    """Convert raw transaction to feature vector"""
    return np.array([[
        transaction['amount_normalized'],
        transaction['merchant_encoded'],
        transaction['location_encoded'],
        transaction['time_of_day'],
        transaction['transaction_count'],
        transaction['avg_amount'],
        transaction['std_amount']
    ]])

@app.route('/predict', methods=['POST'])
def predict_fraud():
    data = request.json
    
    # Preprocess
    X = preprocess_transaction(data)
    
    # Predict fraud probability
    fraud_prob = xgb_model.predict_proba(X)[0][1]
    
    # Isolation Forest check
    iso_pred = iso_model.predict(X)[0]
    
    # SHAP explanation
    shap_values = explainer.shap_values(X)
    feature_names = features
    
    explanation = {}
    for i, fname in enumerate(feature_names):
        explanation[fname] = round(float(shap_values[0][i]), 3)
    
    response = {
        'transaction_id': data.get('transaction_id', 'TX000'),
        'fraud_probability': round(float(fraud_prob), 3),
        'anomaly_score': 'Anomaly' if iso_pred == -1 else 'Normal',
        'explanation': explanation,
        'confidence_score': round(max(fraud_prob, 1 - fraud_prob), 3)
    }
    
    return jsonify(response)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)