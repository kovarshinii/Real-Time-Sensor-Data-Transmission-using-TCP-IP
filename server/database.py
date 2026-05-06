import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

db_path = os.path.join(BASE_DIR, '..', 'data', 'sensor_data.db')

conn = sqlite3.connect(db_path, check_same_thread=False)

cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS sensor_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sensor_id TEXT,
    temperature INTEGER,
    humidity INTEGER,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
''')

conn.commit()

print("Database connected successfully")

def insert_data(sensor_id, temperature, humidity):

    cursor.execute('''
    INSERT INTO sensor_logs(sensor_id, temperature, humidity)
    VALUES (?, ?, ?)
    ''', (sensor_id, temperature, humidity))

    conn.commit()