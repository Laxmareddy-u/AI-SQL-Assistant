"""Layer 3: execute validated SQL on SQLite using a READ-ONLY connection."""
import sqlite3

MAX_ROWS = 200


def run_query(sql: str, db_path: str):
    """Returns (columns, rows). The connection is opened read-only (mode=ro),
    so even if a bad query slipped through, SQLite would refuse to write."""
    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    try:
        cur = conn.cursor()
        cur.execute(sql)
        columns = [d[0] for d in cur.description] if cur.description else []
        rows = cur.fetchmany(MAX_ROWS)
        return columns, rows
    finally:
        conn.close()
