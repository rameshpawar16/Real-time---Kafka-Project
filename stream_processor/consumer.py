# prediction_logic.txt
# Kafka Consumer + ML Prediction

from kafka import KafkaConsumer
import json
import joblib
import pandas as pd

BOOTSTRAP_SERVER = "localhost:9092"
TOPIC_NAME = "fraud_transactions"

# Load trained model
model = joblib.load("fraud_model.pkl")

consumer = KafkaConsumer(
    TOPIC_NAME,
    bootstrap_servers=BOOTSTRAP_SERVER,
    value_deserializer=lambda m: json.loads(m.decode("utf-8")),
    group_id="fraud_group",
    auto_offset_reset="earliest"
)

print("Consumer started...")

for message in consumer:
    transaction = message.value

    df = pd.DataFrame([transaction])
    features = df[["amount", "device_type", "location"]]

    prediction = model.predict(features)[0]

    result = "FRAUD" if prediction == 1 else "NOT FRAUD"

    output_line = f"Transaction {transaction['transaction_id']} → {result}"

    print(output_line)

    with open("output/predictions.log", "a", encoding="utf-8") as file:
        file.write(output_line + "\n")
        