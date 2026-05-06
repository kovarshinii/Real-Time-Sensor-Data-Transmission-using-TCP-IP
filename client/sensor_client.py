import socket
import json
import time
import random

HOST = '127.0.0.1'
PORT = 10000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((HOST, PORT))

sensor_id = "SENSOR_1"

try:

    while True:

        data = {
            "sensor_id": sensor_id,
            "temperature": random.randint(20, 60),
            "humidity": random.randint(30, 90)
        }

        message = json.dumps(data)

        client.send((message + "\n").encode())

        print(f"Sent: {message}")

        time.sleep(2)

except KeyboardInterrupt:

    print("Closing connection...")

    client.close()