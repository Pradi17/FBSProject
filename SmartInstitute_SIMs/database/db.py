"""MySQL connection and reusable, whitelist-based CRUD operations."""
import mysql.connector
from config import DB_CONFIG

def get_connection():
    """Return a new MySQL connection."""
    return mysql.connector.connect(**DB_CONFIG)

def test_connection():
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("SELECT DATABASE()")
        return cur.fetchone()[0]
    finally:
        conn.close()

def fetch_all(table, columns):
    allowed = TABLE_COLUMNS.get(table)
    if not allowed or any(c not in allowed for c in columns):
        raise ValueError("Invalid table or column selection")
    sql = f"SELECT {', '.join(columns)} FROM {table} ORDER BY 1 DESC"
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(sql)
        return cur.fetchall()
    finally:
        conn.close()

def insert_record(table, data):
    allowed = TABLE_COLUMNS.get(table)
    if not allowed or not data or any(c not in allowed for c in data):
        raise ValueError("Invalid table or columns")
    cols = list(data)
    sql = f"INSERT INTO {table} ({', '.join(cols)}) VALUES ({', '.join(['%s'] * len(cols))})"
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(sql, [data[c] for c in cols])
        conn.commit()
        return cur.lastrowid
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def update_record(table, pk, record_id, data):
    allowed = TABLE_COLUMNS.get(table)
    if not allowed or pk not in allowed or not data or any(c not in allowed for c in data):
        raise ValueError("Invalid table or columns")
    cols = list(data)
    sql = f"UPDATE {table} SET {', '.join(c + '=%s' for c in cols)} WHERE {pk}=%s"
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(sql, [data[c] for c in cols] + [record_id])
        conn.commit()
        return cur.rowcount
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def delete_record(table, pk, record_id):
    allowed = TABLE_COLUMNS.get(table)
    if not allowed or pk not in allowed:
        raise ValueError("Invalid table or primary key")
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(f"DELETE FROM {table} WHERE {pk}=%s", (record_id,))
        conn.commit()
        return cur.rowcount
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

TABLE_COLUMNS = {
    "students": ["student_id","full_name","email","phone","gender","course","batch_id","admission_date"],
    "trainers": ["trainer_id","name","email","phone","subject"],
    "batches": ["batch_id","batch_name","course","trainer_id","start_date","end_date"],
    "attendance": ["attendance_id","student_id","attendance_date","status","remarks"],
    "fee_payments": ["payment_id","student_id","total_fee","paid_amount","payment_date","payment_mode","receipt_no"],
    "examinations": ["exam_id","exam_name","subject","exam_date","total_marks"],
    "exam_results": ["result_id","exam_id","student_id","obtained_marks"],
    "mock_interviews": ["mock_id","student_id","mock_date","technical_marks","communication_marks","feedback"],
}
