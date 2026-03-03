import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib

np.random.seed(42)

data_size = 2000

data = pd.DataFrame({
    "amount": np.random.randint(100, 10000, data_size),
    "device_type": np.random.choice([0, 1], data_size),
    "location": np.random.choice([0, 1, 2], data_size),
    "is_fraud": np.random.choice([0, 1], data_size, p=[0.9, 0.1])
})

X = data.drop("is_fraud", axis=1)
y = data["is_fraud"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestClassifier()
model.fit(X_train, y_train)

joblib.dump(model, "fraud_model.pkl")

print("Model trained and saved successfully.")