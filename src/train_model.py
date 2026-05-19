import pandas as pd
from sklearn.ensemble import IsolationForest
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib

# Load preprocessed data
df = pd.read_csv('data/preprocessed_transactions.csv')

# Features and target
features = [
    'amount_normalized', 'merchant_encoded', 'location_encoded', 'time_of_day',
    'transaction_count', 'avg_amount', 'std_amount'
]
X = df[features]
y = df['is_fraud']

# Train XGBoost
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

xgb_model = XGBClassifier(n_estimators=100, random_state=42)
xgb_model.fit(X_train, y_train)

y_pred = xgb_model.predict(X_test)
print("XGBoost Classification Report:")
print(classification_report(y_test, y_pred))

# Save XGBoost model
joblib.dump(xgb_model, 'models/xgb_model.pkl')

# Train Isolation Forest (unsupervised)
iso_model = IsolationForest(contamination=0.05, random_state=42)
iso_model.fit(X)

# Predict anomalies (-1 for anomaly)
anomalies = iso_model.predict(X)
df['iso_anomaly'] = anomalies

print(f"Isolation Forest anomalies: {(anomalies == -1).sum()}")

# Save Isolation Forest model
joblib.dump(iso_model, 'models/iso_model.pkl')

print("Models trained and saved.")