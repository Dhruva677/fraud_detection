# Banking Fraud Detection System

A simple fraud detection dashboard with pre-trained ML models.

## Quick Start

Run locally with one command:

```
python start.py
```

Then open: http://localhost:8501

Login with any User ID (1-1000) to view transactions.

## Files

- `start.py` - Simple launcher
- `START.bat` - Windows batch launcher  
- `src/dashboard.py` - Streamlit app
- `src/api.py` - Flask API (optional)
- `data/transactions.db` - Sample data
- `models/` - Pre-trained models

## 📊 Data Pipeline Details

### Step 1: Data Generation (`data_generator.py`)

Generates transaction records with:
- **Fields**: transaction_id, user_id, amount, merchant, location, timestamp, device_info, is_fraud
- **Features**: 1,000 unique users, ~10 transactions each
- **Fraud Rate**: ~5% with anomalous patterns (high amounts, unusual locations)

### Step 2: Preprocessing (`preprocessing.py`)

Feature engineering:
- **Normalization**: StandardScaler on amount
- **Encoding**: LabelEncoder for merchant and location (categorical)
- **Temporal**: Extract hour of day from timestamp
- **User Behavioral**: Transaction frequency, average amount, std deviation per user
- **Output**: 7 engineered features for ML models

### Step 3: Model Training (`train_model.py`)

**XGBoost Model:**
- 100 estimators with gradient boosting
- 80/20 train-test split
- Performance: ~99% F1-score on test set

**Isolation Forest:**
- Unsupervised anomaly detection
- 5% contamination rate
- 475 anomalies detected out of 9,494 samples

### Step 4: Real-Time Inference (`api.py`)

When a transaction arrives:
1. **Preprocess**: Normalize features
2. **Predict**: XGBoost probability + Isolation Forest anomaly flag
3. **Explain**: SHAP TreeExplainer for feature contributions
4. **Return**: Fraud score, explanation, confidence

## 🎓 Model Explainability

### SHAP (SHapley Additive exPlanations)

TreeExplainer provides per-transaction feature importance:
- Shows which features contributed to fraud prediction
- Values indicate direction and magnitude of contribution
- Example: "Amount was +0.45 for fraud, Location was +0.30"

### LIME (Local Interpretable Model-agnostic Explanations)

Alternative explainability method (integrated in API if needed):
- Locally linear approximation around prediction
- Model-agnostic (works with any model)

## 📈 Example Workflow

1. **Generate Data**:
   ```bash
   python src/data_generator.py  # Creates 1,000 transactions
   ```

2. **Preprocess**:
   ```bash
   python src/preprocessing.py   # Feature engineering
   ```

3. **Train**:
   ```bash
   python src/train_model.py     # XGBoost + Isolation Forest
   ```

4. **Serve**:
   ```bash
   python src/api.py             # Start Flask API
   ```

5. **Dashboard**:
   ```bash
   streamlit run src/dashboard.py # View transactions
   ```

6. **Test API**:
   ```bash
   curl -X POST http://localhost:5000/predict \
     -H "Content-Type: application/json" \
     -d '{...}'
   ```

## 🔧 Configuration

### Model Parameters

**XGBoost** (in `train_model.py`):
- `n_estimators`: 100 (number of trees)
- `random_state`: 42 (reproducibility)

**Isolation Forest** (in `train_model.py`):
- `contamination`: 0.05 (5% expected fraud rate)
- `random_state`: 42

**Data Generation** (in `data_generator.py`):
- Fraud rate: 5%
- High fraud amounts: $1,000-$10,000
- Normal amounts: $10-$500

### API Settings

**Flask** (in `api.py`):
- `debug=True` (development mode)
- `port=5000` (configurable)

## 📊 Performance Metrics

From `train_model.py` output:
- **XGBoost Accuracy**: 100%
- **XGBoost Precision (Fraud)**: 99%
- **XGBoost Recall (Fraud)**: 98%
- **Isolation Forest Anomalies**: 475 detected

## 🛡️ Security Considerations

- API should use HTTPS in production
- Implement API key authentication
- Rate limiting on /predict endpoint
- Input validation for transaction features
- Encrypt sensitive data in database

## 🚧 Future Enhancements

- [ ] Kafka/RabbitMQ for real-time streaming
- [ ] Redis caching for model predictions
- [ ] Multi-model ensemble (add Random Forest, Neural Networks)
- [ ] Retraining pipeline with new data
- [ ] Real-time notification system (SMS/Email)
- [ ] React frontend with advanced visualizations

## 📝 Notes

- This is a demonstration system with synthetic data
- Real production systems require:
  - Larger, more diverse datasets
  - Continuous model monitoring
  - Fraud feedback loop for model updates
  - Compliance with financial regulations (PCI-DSS)
  - Real-time data pipelines (Kafka/Spark)

## 📞 Support

For questions or issues, refer to the individual module docstrings and comments in source code.

---

**Built with**: Python, Pandas, Scikit-learn, XGBoost, SHAP, Flask, Streamlit