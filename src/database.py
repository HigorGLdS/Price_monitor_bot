import sqlite3
from datetime import datetime

DB_PATH = "data/prices.db"


def connect():
    return sqlite3.connect(DB_PATH)


def create_table():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS prices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_name TEXT,
                price REAL,
                created_at TEXT
            )
        """)
        migrate_table(conn)


def migrate_table(conn):
    cursor = conn.cursor()
    cursor.execute("PRAGMA table_info(prices)")
    columns = [col[1] for col in cursor.fetchall()]

    if "product_name" not in columns:
        conn.execute("ALTER TABLE prices ADD COLUMN product_name TEXT")


def save_price(product_name, price):
    with connect() as conn:
        conn.execute(
            "INSERT INTO prices (product_name, price, created_at) VALUES (?, ?, ?)",
            (product_name, price, datetime.now().isoformat())
        )
