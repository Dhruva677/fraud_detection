import sqlite3
import random
from datetime import datetime, timedelta

MERCHANTS = [
    'Blue Sky Market', 'Maple Grocery', 'Evergreen Pharmacy', 'Sunset Diner',
    'Metro Electronics', 'Greenfield Books', 'Urban Coffee', 'FreshMart',
    'Peak Fitness', 'Global Gifts'
]

CITIES = [
    'Springfield', 'Rivertown', 'Oakvale', 'Lakeside', 'Cedar Grove',
    'Fairview', 'Hillcrest', 'Mapleton', 'Brookfield', 'Pine Ridge'
]

DEVICES = [
    'Chrome on Windows 10', 'Safari on iOS', 'Firefox on macOS',
    'Edge on Windows 11', 'Android App', 'iOS App', 'Chrome on Linux',
    'Firefox on Android'
]

# Database setup
def create_db():
    conn = sqlite3.connect('data/transactions.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            transaction_id TEXT PRIMARY KEY,
            user_id INTEGER,
            amount REAL,
            merchant TEXT,
            location TEXT,
            timestamp TEXT,
            device_info TEXT,
            is_fraud INTEGER DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()

# Generate transaction data
def generate_transaction(user_id=None):
    if user_id is None:
        user_id = random.randint(1, 1000)

    amount = round(random.uniform(10, 500), 2)
    merchant = random.choice(MERCHANTS)
    location = random.choice(CITIES)
    timestamp = datetime.now() - timedelta(days=random.randint(0, 365), hours=random.randint(0, 23), minutes=random.randint(0, 59))
    device_info = random.choice(DEVICES)

    is_fraud = 0
    if random.random() < 0.05:  # 5% fraud
        is_fraud = 1
        amount = round(random.uniform(1000, 10000), 2)
        location = random.choice(CITIES)
        merchant = random.choice(MERCHANTS)

    transaction_id = f"TX{random.randint(10000000, 99999999)}"

    return {
        'transaction_id': transaction_id,
        'user_id': user_id,
        'amount': amount,
        'merchant': merchant,
        'location': location,
        'timestamp': timestamp.isoformat(),
        'device_info': device_info,
        'is_fraud': is_fraud
    }

# Insert into DB
def insert_transaction(conn, transaction):
    cursor = conn.cursor()
    cursor.execute('''
        INSERT OR REPLACE INTO transactions 
        (transaction_id, user_id, amount, merchant, location, timestamp, device_info, is_fraud)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        transaction['transaction_id'],
        transaction['user_id'],
        transaction['amount'],
        transaction['merchant'],
        transaction['location'],
        transaction['timestamp'],
        transaction['device_info'],
        transaction['is_fraud']
    ))
    conn.commit()

# Generate and store data
def generate_data(num_transactions=10000):
    create_db()
    conn = sqlite3.connect('data/transactions.db')
    
    for _ in range(num_transactions):
        transaction = generate_transaction()
        insert_transaction(conn, transaction)
    
    conn.close()
    print(f"Generated {num_transactions} transactions.")

if __name__ == "__main__":
    generate_data(1000)