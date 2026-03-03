Topic Name: fraud_transactions
Partitions: 3
Replication Factor: 1

Create topic command:

kafka-topics.sh --create \
--topic fraud_transactions \
--bootstrap-server localhost:9092 \
--partitions 3 \
--replication-factor 1