"""
SQLite Storage - The Firebase replacement.
No credentials. No internet. No auth rules. No billing.
"""

import sqlite3
import time
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'reports.db')

class SQLiteStore:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        conn.execute('''
            CREATE TABLE IF NOT EXISTS reports (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                barrier_type TEXT NOT NULL,
                location TEXT,
                description TEXT,
                emotion TEXT,
                timestamp REAL,
                created TEXT
            )
        ''')
        conn.commit()
        conn.close()

    def save_report(self, barrier_type, location, description, emotion):
        conn = sqlite3.connect(self.db_path)
        conn.execute(
            'INSERT INTO reports (barrier_type, location, description, emotion, timestamp, created) VALUES (?, ?, ?, ?, ?, ?)',
            (barrier_type, location, description, emotion, time.time(), time.strftime('%Y-%m-%d %H:%M:%S'))
        )
        conn.commit()
        conn.close()

    def get_reports(self, limit=50):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        rows = conn.execute('SELECT * FROM reports ORDER BY timestamp DESC LIMIT ?', (limit,)).fetchall()
        conn.close()
        return [dict(r) for r in rows]

    def count_reports(self):
        conn = sqlite3.connect(self.db_path)
        count = conn.execute('SELECT COUNT(*) FROM reports').fetchone()[0]
        conn.close()
        return count
