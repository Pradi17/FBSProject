"""Simple classroom authentication with SHA-256 password hashing."""
import hashlib
from database.db import get_connection

def hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def ensure_demo_admin():
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("SELECT admin_id FROM admins WHERE username=%s", ("admin",))
        if cur.fetchone() is None:
            cur.execute("INSERT INTO admins (username,password_hash) VALUES (%s,%s)",
                        ("admin", hash_password("admin123")))
            conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def authenticate(username, password):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("SELECT password_hash FROM admins WHERE username=%s", (username.strip(),))
        row = cur.fetchone()
        return bool(row and row[0] == hash_password(password))
    finally:
        conn.close()
