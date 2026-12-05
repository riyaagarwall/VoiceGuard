
import sqlite3
import json
import hashlib
from pathlib import Path
from datetime import datetime, timezone


# Store the database inside the existing data folder.
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATABASE_PATH = DATA_DIR / "voiceguard.db"


def get_connection():
    """Create a connection to the VoiceGuard SQLite database."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():
    """Create the audit history table if it does not exist."""

    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS audit_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                transcript_hash TEXT NOT NULL,
                violations TEXT NOT NULL,
                risk_score INTEGER NOT NULL,
                risk_level TEXT NOT NULL,
                total_violations INTEGER NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        connection.commit()


def save_analysis(transcript, result):
    """Save analysis metadata without storing the raw transcript."""

    transcript_hash = hashlib.sha256(
        transcript.encode("utf-8")
    ).hexdigest()

    violations = result.get("violations", [])
    risk = result.get("risk", {})

    with get_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO audit_logs (
                transcript_hash,
                violations,
                risk_score,
                risk_level,
                total_violations,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            transcript_hash,
            json.dumps(violations),
            risk.get("risk_score", 0),
            risk.get("risk_level", "UNKNOWN"),
            risk.get("total_violations", len(violations)),
            datetime.now(timezone.utc).isoformat()
        ))

        connection.commit()
        return cursor.lastrowid


def get_recent_analyses(limit=50):
    """Return the latest analysis records."""

    if not isinstance(limit, int) or limit < 1:
        raise ValueError("Limit must be a positive integer.")

    with get_connection() as connection:
        rows = connection.execute("""
            SELECT *
            FROM audit_logs
            ORDER BY id DESC
            LIMIT ?
        """, (limit,)).fetchall()

        results = []

        for row in rows:
            record = dict(row)
            record["violations"] = json.loads(
                record["violations"]
            )
            results.append(record)

        return results


def get_analysis_by_id(analysis_id):
    """Retrieve one analysis using its unique ID."""

    with get_connection() as connection:
        row = connection.execute("""
            SELECT *
            FROM audit_logs
            WHERE id = ?
        """, (analysis_id,)).fetchone()

        if row is None:
            return None

        record = dict(row)
        record["violations"] = json.loads(
            record["violations"]
        )

        return record


# Initialize the database when this module is imported.
initialize_database()
