import sqlite3
import pandas as pd
import os
from io import StringIO  # ✅ Қажетті модуль

DB_PATH = "data/user_data.db"

def init_db():
    if not os.path.exists("data"):
        os.makedirs("data")
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS user_tables (
            email TEXT,
            table_name TEXT,
            data TEXT,
            PRIMARY KEY (email, table_name)
        )
    """)
    conn.close()

def save_user_table(email, table_name, df):
    conn = sqlite3.connect(DB_PATH)
    csv_data = df.to_csv(index=False)
    conn.execute("REPLACE INTO user_tables (email, table_name, data) VALUES (?, ?, ?)",
                 (email, table_name, csv_data))
    conn.commit()
    conn.close()

def load_user_table(email, table_name):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.execute("SELECT data FROM user_tables WHERE email = ? AND table_name = ?", (email, table_name))
    row = cursor.fetchone()
    conn.close()
    if row:
        return pd.read_csv(StringIO(row[0]))  # ✅ Дұрыс пайдаланылған
    return None

def list_user_tables(email):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.execute("SELECT table_name FROM user_tables WHERE email = ?", (email,))
    tables = [row[0] for row in cursor.fetchall()]
    conn.close()
    return tables
