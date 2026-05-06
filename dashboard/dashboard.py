import streamlit as st
import sqlite3
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

db_path = os.path.join(BASE_DIR, '..', 'data', 'sensor_data.db')

conn = sqlite3.connect(db_path)

query = "SELECT * FROM sensor_logs ORDER BY timestamp DESC"

df = pd.read_sql_query(query, conn)

st.title("Real-Time Sensor Dashboard")

st.dataframe(df)

if not df.empty:
    st.line_chart(df[['temperature', 'humidity']])