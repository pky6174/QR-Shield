import json
import sqlite3
from datetime import UTC, datetime


def connect(db_path):
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    return connection

def init_db(db_path):
    with connect(db_path) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS scans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                source TEXT NOT NULL,
                content TEXT NOT NULL,
                risk_level TEXT NOT NULL,
                risk_score INTEGER NOT NULL,
                threat_verdict TEXT NOT NULL,
                result_json TEXT NOT NULL
            )
        """)

def save_scan(db_path, source, content, result, threat_verdict):
    created = datetime.now(UTC).isoformat()
    with connect(db_path) as db:
        cursor = db.execute("""
            INSERT INTO scans
            (created_at, source, content, risk_level, risk_score, threat_verdict, result_json)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (created, source, content[:4096], result["risk_level"],
              int(result["risk_score"]), threat_verdict,
              json.dumps(result, ensure_ascii=False)))
        return cursor.lastrowid

def list_scans(db_path, limit=100):
    with connect(db_path) as db:
        rows = db.execute(
            "SELECT id, created_at, source, content, risk_level, risk_score, threat_verdict FROM scans ORDER BY id DESC LIMIT ?",
            (limit,)
        ).fetchall()
        return [dict(row) for row in rows]

def get_scan(db_path, scan_id):
    with connect(db_path) as db:
        row = db.execute("SELECT * FROM scans WHERE id = ?", (scan_id,)).fetchone()
        if not row:
            return None
        record = dict(row)
        record["result"] = json.loads(record.pop("result_json"))
        return record
