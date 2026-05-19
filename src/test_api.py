import requests
import json

# Test API endpoint
API_URL = "http://localhost:5000"

# Test sample transactions
test_transactions = [
    {
        "transaction_id": "TX001",
        "amount_normalized": -0.5,  # Normal amount
        "merchant_encoded": 3,
        "location_encoded": 5,
        "time_of_day": 14,
        "transaction_count": 25,
        "avg_amount": 150.5,
        "std_amount": 75.2
    },
    {
        "transaction_id": "TX002",
        "amount_normalized": 2.5,  # HIGH amount (anomalous)
        "merchant_encoded": 8,
        "location_encoded": 2,  # Different location
        "time_of_day": 3,  # Unusual time
        "transaction_count": 5,
        "avg_amount": 100.0,
        "std_amount": 50.0
    }
]

def test_health():
    """Test API health endpoint"""
    print("\n=== Testing Health Check ===")
    response = requests.get(f"{API_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")

def test_prediction(transaction):
    """Test fraud prediction"""
    print(f"\n=== Testing Prediction for {transaction['transaction_id']} ===")
    response = requests.post(
        f"{API_URL}/predict",
        json=transaction,
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"Transaction ID: {result['transaction_id']}")
        print(f"Fraud Probability: {result['fraud_probability']}")
        print(f"Anomaly Score: {result['anomaly_score']}")
        print(f"Confidence: {result['confidence_score']}")
        print(f"\nFeature Contributions:")
        for feature, value in result['explanation'].items():
            print(f"  {feature}: {value}")
    else:
        print(f"Error: {response.status_code}")
        print(response.text)

if __name__ == "__main__":
    print("🧪 Banking Fraud Detection API Tester")
    print("=" * 50)
    
    # Test health
    try:
        test_health()
    except Exception as e:
        print(f"Error connecting to API: {e}")
        print("Make sure to run: python src/api.py")
        exit(1)
    
    # Test predictions
    for txn in test_transactions:
        test_prediction(txn)