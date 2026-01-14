import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).parent / "app.db"

def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# Initialize DB and tables
def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        created_at TIMESTAMP NOT NULL
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS complaints (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        message TEXT NOT NULL,
        priority TEXT,
        agent TEXT,
        username TEXT,
        created_at TIMESTAMP NOT NULL
    )
    """)

    conn.commit()
    conn.close()

# User helpers
def create_user(username, password_hash, email=None, role='user'):
    conn = get_conn()
    cur = conn.cursor()
    now = datetime.utcnow()
    try:
        cur.execute(
            "INSERT INTO users (username, password, email, role, created_at) VALUES (?, ?, ?, ?, ?)",
            (username, password_hash, email, role, now)
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def get_user(username):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username = ?", (username,))
    row = cur.fetchone()
    conn.close()
    return dict(row) if row else None


def get_user_by_email(email):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE email = ?", (email,))
    row = cur.fetchone()
    conn.close()
    return dict(row) if row else None


def set_reset_token(username, token, expiry):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("UPDATE users SET reset_token = ?, reset_expiry = ? WHERE username = ?", (token, expiry, username))
    conn.commit()
    conn.close()


def get_user_by_token(token):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE reset_token = ?", (token,))
    row = cur.fetchone()
    conn.close()
    return dict(row) if row else None


def clear_reset_token(username):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("UPDATE users SET reset_token = NULL, reset_expiry = NULL WHERE username = ?", (username,))
    conn.commit()
    conn.close()


def update_user_password(username, new_hash):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("UPDATE users SET password = ? WHERE username = ?", (new_hash, username))
    conn.commit()
    conn.close()

# Ensure DB has recent columns (add columns if they don't exist)
# SQLite allows adding columns using ALTER TABLE — ignore if they already exist
# Add/update optional columns (email, role, reset token/expiry)
for col_stmt in [
    "ALTER TABLE users ADD COLUMN email TEXT",
    "ALTER TABLE users ADD COLUMN role TEXT DEFAULT 'user'",
    "ALTER TABLE users ADD COLUMN reset_token TEXT",
    "ALTER TABLE users ADD COLUMN reset_expiry TIMESTAMP",
]:
    try:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute(col_stmt)
    except sqlite3.OperationalError:
        pass
    finally:
        try:
            conn.close()
        except:
            pass

# Add complaint optional columns (status, resolved_at)
for col_stmt in [
    "ALTER TABLE complaints ADD COLUMN status TEXT DEFAULT 'open'",
    "ALTER TABLE complaints ADD COLUMN resolved_at TIMESTAMP",
]:
    try:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute(col_stmt)
    except sqlite3.OperationalError:
        pass
    finally:
        try:
            conn.close()
        except:
            pass

# Complaint helpers
def add_complaint_record(message, priority, agent, username=None, status='open'):
    conn = get_conn()
    cur = conn.cursor()
    now = datetime.utcnow()
    cur.execute(
        "INSERT INTO complaints (message, priority, agent, username, status, created_at) VALUES (?, ?, ?, ?, ?, ?)",
        (message, priority, agent, username, status, now)
    )
    conn.commit()
    conn.close()


def get_all_complaints():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM complaints ORDER BY created_at DESC")
    rows = cur.fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_complaints_by_user(username):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM complaints WHERE username = ? ORDER BY created_at DESC", (username,))
    rows = cur.fetchall()
    conn.close()
    return [dict(r) for r in rows]


def update_complaint_status(complaint_id, status, resolved_at=None):
    conn = get_conn()
    cur = conn.cursor()
    if resolved_at:
        cur.execute("UPDATE complaints SET status = ?, resolved_at = ? WHERE id = ?", (status, resolved_at, complaint_id))
    else:
        cur.execute("UPDATE complaints SET status = ? WHERE id = ?", (status, complaint_id))
    conn.commit()
    conn.close()

# Ensure DB exists when module imported
init_db()
