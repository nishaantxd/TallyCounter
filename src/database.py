import sqlite3
import os
import sys
from datetime import datetime, timedelta

def get_business_day_str():
    """
    Return the current 'business day' as YYYY-MM-DD string.
    Days run from 4:00 AM to 3:59 AM (so late nights belong to the previous day).
    """
    now = datetime.now()
    if now.hour < 4:
        # Before 4am: count towards yesterday
        business_date = now - timedelta(days=1)
    else:
        # 4am or later: count towards today
        business_date = now
    return business_date.strftime('%Y-%m-%d')

def get_data_dir():
    # When frozen by PyInstaller, store db next to the .exe
    # When running normally, store next to the script
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))

class Database:
    def __init__(self, db_name='tally_counter.db'):
        self.db_path = os.path.join(get_data_dir(), db_name)
        # Allow connections across threads, but each instance should be used in one thread only
        self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self.create_tables()

    def create_tables(self):
        with self.conn:
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS daily_counts (
                    date TEXT PRIMARY KEY,
                    max_instances INTEGER NOT NULL
                )
            """)
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS instance_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date TEXT NOT NULL,
                    timestamp DATETIME NOT NULL,
                    instance_count INTEGER NOT NULL
                )
            """)
            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS config (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                )
            """)

    def set_config(self, key, value):
        with self.conn:
            self.conn.execute("""
                INSERT OR REPLACE INTO config (key, value)
                VALUES (?, ?)
            """, (key, value))

    def get_config(self, key):
        with self.conn:
            cursor = self.conn.execute("SELECT value FROM config WHERE key = ?", (key,))
            result = cursor.fetchone()
            return result[0] if result else None

    def update_daily_max(self, date, count):
        with self.conn:
            cursor = self.conn.execute("SELECT max_instances FROM daily_counts WHERE date = ?", (date,))
            result = cursor.fetchone()
            if result:
                if count > result[0]:
                    self.conn.execute("UPDATE daily_counts SET max_instances = ? WHERE date = ?", (count, date))
            else:
                self.conn.execute("INSERT INTO daily_counts (date, max_instances) VALUES (?, ?)", (date, count))

    def get_counts_for_month(self, year, month):
        date_prefix = f"{year}-{month:02d}"
        with self.conn:
            cursor = self.conn.execute("SELECT date, max_instances FROM daily_counts WHERE date LIKE ?", (date_prefix + '%',))
            return cursor.fetchall()

    def get_counts_for_range(self, start_date, end_date):
        """Return rows where date is between start_date and end_date (inclusive, 'YYYY-MM-DD' strings)."""
        with self.conn:
            cursor = self.conn.execute(
                "SELECT date, max_instances FROM daily_counts WHERE date >= ? AND date <= ? ORDER BY date",
                (start_date, end_date)
            )
            return cursor.fetchall()

    def log_instance_count(self, date, instance_count):
        """Log an instance count sample with timestamp."""
        from datetime import datetime
        timestamp = datetime.now().isoformat()
        with self.conn:
            self.conn.execute(
                "INSERT INTO instance_logs (date, timestamp, instance_count) VALUES (?, ?, ?)",
                (date, timestamp, instance_count)
            )

    def get_instance_logs_for_range(self, start_date, end_date):
        """Return all instance log entries for the given date range."""
        with self.conn:
            cursor = self.conn.execute(
                "SELECT date, timestamp, instance_count FROM instance_logs WHERE date >= ? AND date <= ? ORDER BY timestamp",
                (start_date, end_date)
            )
            return cursor.fetchall()

    def get_instance_logs_for_date(self, date):
        """Return all instance log entries for a specific date."""
        with self.conn:
            cursor = self.conn.execute(
                "SELECT date, timestamp, instance_count FROM instance_logs WHERE date = ? ORDER BY timestamp",
                (date,)
            )
            return cursor.fetchall()
