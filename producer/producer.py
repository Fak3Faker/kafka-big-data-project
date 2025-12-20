from kafka import KafkaProducer
import json
import time
from datetime import datetime

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

events = [
    {"user_id": 1, "action": "login", "timestamp": str(datetime.now())},
    {"user_id": 2, "action": "view_product", "timestamp": str(datetime.now())},
    {"user_id": 3, "action": "logout", "timestamp": str(datetime.now())}
]

for event in events:
    producer.send('user-events', event)
    print(f"Sent: {event}")
    time.sleep(1)

producer.flush()
producer.close()
