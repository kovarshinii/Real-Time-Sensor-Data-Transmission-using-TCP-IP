import socket
import threading
import json

from database import insert_data
from alerts import check_alerts

HOST = '127.0.0.1'
PORT = 10000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind((HOST, PORT))

server.listen()

print("Server Started...")

def handle_client(conn, addr):

    print(f"Connected: {addr}")

    while True:

        try:
            data = conn.recv(1024).decode().strip()

            if not data:
                break

            sensor_data = json.loads(data)

            sensor_id = sensor_data['sensor_id']
            temperature = sensor_data['temperature']
            humidity = sensor_data['humidity']

            print(sensor_data)

            insert_data(sensor_id, temperature, humidity)

            check_alerts(temperature)

        except Exception as e:
            print("Error:", e)
            break

    conn.close()

while True:

    conn, addr = server.accept()

    thread = threading.Thread(
        target=handle_client,
        args=(conn, addr)
    )

    thread.start()