# migrate_db.py
import sqlite3
import sys

DB = "adaptive_learning.db"

def table_columns(conn, table):
    cur = conn.execute(f"PRAGMA table_info({table})")
    return [r[1] for r in cur.fetchall()]

def add_column(conn, table, column_def):
    print(f"Adding column to {table}: {column_def}")
    conn.execute(f"ALTER TABLE {table} ADD COLUMN {column_def}")
    conn.commit()

def main():
    conn = sqlite3.connect(DB)