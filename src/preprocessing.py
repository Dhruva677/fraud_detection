import sqlite3
import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler
from datetime import datetime
import numpy as np

# Load data from DB
def load_data():
    conn = sqlite3.connect('data/transactions.db')
    df = pd.read_sql_query("SELECT * FROM transactions", conn)
    conn.close()
    return df

# Preprocessing
def preprocess_data(df):
    # Convert timestamp to datetime
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    # Extract time of day (hour)
    df['time_of_day'] = df['timestamp'].dt.hour
    
    # Encode categorical features
    le_merchant = LabelEncoder()
    df['merchant_encoded'] = le_merchant.fit_transform(df['merchant'])
    
    le_location = LabelEncoder()
    df['location_encoded'] = le_location.fit_transform(df['location'])
    
    # Normalize amount
    scaler = StandardScaler()
    df['amount_normalized'] = scaler.fit_transform(df[['amount']])
    
    # Derive features per user
    user_stats = df.groupby('user_id').agg(
        transaction_count=('transaction_id', 'count'),
        avg_amount=('amount', 'mean'),
        std_amount=('amount', 'std')
    ).fillna(0)
    
    df = df.merge(user_stats, on='user_id', how='left')
    
    # Features for model
    features = [
        'amount_normalized', 'merchant_encoded', 'location_encoded', 'time_of_day',
        'transaction_count', 'avg_amount', 'std_amount'
    ]
    
    X = df[features]
    y = df['is_fraud']
    
    return X, y, df

if __name__ == "__main__":
    df = load_data()
    X, y, df_processed = preprocess_data(df)
    print("Data preprocessed.")
    print(f"Features shape: {X.shape}")
    print(f"Fraud cases: {y.sum()}")
    
    # Save preprocessed data
    df_processed.to_csv('data/preprocessed_transactions.csv', index=False)