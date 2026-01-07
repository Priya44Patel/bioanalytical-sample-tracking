from datetime import datetime
from database import get_connection

def log_audit(table, record_id, action, old, new, user):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO audit_trail
        (table_name, record_id, action, old_value, new_value, changed_by, changed_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        table,
        record_id,
        action,
        str(old),
        str(new),
        user,
        datetime.utcnow().isoformat()
    ))

    conn.commit()
    conn.close()
