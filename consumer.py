from confluent_kafka import Consumer
import json

consumer = Consumer({
    "bootstrap.servers": "localhost:9092",
    "group.id": "orders_group",
    "auto.offset.reset": "earliest"
})

consumer.subscribe(["orders_stream"])

while True:
    msg = consumer.poll(1.0)
    if msg is None:
        continue
    if msg.error():
        print(msg.error())
        continue

    order = json.loads(msg.value().decode("utf-8"))
    print("Received:", order)