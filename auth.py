from passlib.hash import pbkdf2_sha256
from database import get_connection

def create_user(username, password, role):
    conn = get_connection()
    cur = conn.cursor()

    password_hash = pbkdf2_sha256.hash(password)

    cur.execute("""
        INSERT INTO users (username, password_hash, role)
        VALUES (?, ?, ?)
    """, (username, password_hash, role))

    conn.commit()
    conn.close()

def authenticate(username, password):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT password_hash, role
        FROM users
        WHERE username=? AND active=1
    """, (username,))

    row = cur.fetchone()
    conn.close()

    if not row:
        return None

    stored_hash, role = row

    if pbkdf2_sha256.verify(password, stored_hash):
        return {"username": username, "role": role}

    return None
