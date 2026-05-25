import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import joblib

# Sample simple dataset
data = {
    "amount": [100, 2000, 150, 5000, 120],
    "device_risk": [1, 9, 2, 10, 1],
    "ip_risk": [1, 8, 1, 9, 2],
    "is_fraud": [0, 1, 0, 1, 0]
}

df = pd.DataFrame(data)

X = df.drop("is_fraud", axis=1)
y = df["is_fraud"]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = RandomForestClassifier()
model.fit(X_scaled, y)

joblib.dump(model, "fraud_model.pkl")
joblib.dump(scaler, "scaler.pkl")

print("Simple Fraud Model Trained")