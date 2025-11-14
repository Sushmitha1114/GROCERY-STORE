# models/database.py
import sqlite3
from config import Config

def connect_db():
    return sqlite3.connect(Config.DATABASE)

def init_db():
    with connect_db() as db:
        db.execute('''
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                price REAL NOT NULL
            )
        ''')
