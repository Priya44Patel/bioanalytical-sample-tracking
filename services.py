import pandas as pd
from datetime import datetime
from database import get_connection

# ---------- RECEIVE SAMPLES ----------
def receive_samples_from_csv(csv_file, user):
    df = pd.read_csv(csv_file)

    required = {"sample_id", "program", "project", "analyte"}
    if not required.issubset(df.columns):
        raise ValueError("CSV must contain: sample_id, program, project, analyte")

    conn = get_connection()
    cur = conn.cursor()

    for _, r in df.iterrows():
        cur.execute("""
            INSERT OR IGNORE INTO samples
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            str(r["sample_id"]),
            str(r["program"]),
            str(r["project"]),
            str(r["analyte"]),
            "RECEIVED",
            0,
            user,
            datetime.utcnow().isoformat()
        ))

    conn.commit()
    conn.close()


# ---------- ANALYZE WITH CORRECT FREEZE–THAW LOGIC ----------
def analyze_samples_from_csv(csv_file):
    """
    Logic:
    - If sample status != ANALYZED → set freeze_thaw = 1
    - If sample status == ANALYZED → freeze_thaw += 1
    """
    df = pd.read_csv(csv_file)

    if "sample_id" not in df.columns:
        raise ValueError("CSV must contain sample_id")

    conn = get_connection()
    cur = conn.cursor()

    for sid in df["sample_id"]:
        sid = str(sid)

        # Fetch current status and freeze_thaw
        cur.execute("""
            SELECT status, freeze_thaw_count
            FROM samples
            WHERE sample_id = ?
        """, (sid,))

        row = cur.fetchone()

        if not row:
            # Safety: sample must exist before analysis
            continue

        status, ft_count = row

        if status != "ANALYZED":
            # First analysis
            cur.execute("""
                UPDATE samples
                SET status='ANALYZED',
                    freeze_thaw_count = 1
                WHERE sample_id=?
            """, (sid,))
        else:
            # Re-analysis → freeze-thaw
            cur.execute("""
                UPDATE samples
                SET freeze_thaw_count = freeze_thaw_count + 1
                WHERE sample_id=?
            """, (sid,))

    conn.commit()
    conn.close()


# ---------- QUERY ----------
def get_samples():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM samples")
    rows = cur.fetchall()
    conn.close()
    return rows


# ---------- RESET ----------
def reset_system():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM samples")
    conn.commit()
    conn.close()
