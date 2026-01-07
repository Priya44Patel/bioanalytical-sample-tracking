import sqlite3

DB_PATH = "data/lims.db"

def get_connection():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def create_tables():
    conn = get_connection()
    cur = conn.cursor()

    # USERS
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        username TEXT PRIMARY KEY,
        password_hash TEXT NOT NULL,
        role TEXT NOT NULL,
        active INTEGER DEFAULT 1
    )
    """)

    # SAMPLES
    cur.execute("""
    CREATE TABLE IF NOT EXISTS samples (
        sample_id TEXT PRIMARY KEY,
        program TEXT NOT NULL,
        project TEXT NOT NULL,
        analyte TEXT,
        status TEXT,
        freeze_thaw_count INTEGER DEFAULT 0,
        created_by TEXT,
        created_at TEXT
    )
    """)

    conn.commit()
    conn.close()
