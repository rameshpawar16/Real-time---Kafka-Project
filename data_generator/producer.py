import json
import time
import random
from kafka import KafkaProducer

# Load config
with open("data_generator/producer_config.json") as f:
    config = json.load(f)

producer = KafkaProducer(
    bootstrap_servers=config["bootstrap_server"],
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

print("Producer started...")

while True:
    transaction = {
        "transaction_id": random.randint(1000, 9999),
        "amount": random.randint(100, 10000),
        "device_type": random.choice([0, 1]),
        "location": random.choice([0, 1, 2])
    }

    producer.send(config["topic_name"], transaction)
    print("Sent:", transaction)

    time.sleep(config["interval_seconds"])