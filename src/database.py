
import sqlite3
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "travel_assistant.db"


def get_connection():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def init_db():
    connection = get_connection()
    cursor = connection.cursor()

    # Travel requests
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS travel_requests (
            request_id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id TEXT NOT NULL,
            destination TEXT NOT NULL,
            country TEXT NOT NULL,
            amount REAL NOT NULL,
            purpose TEXT NOT NULL,
            travel_date TEXT,
            status TEXT NOT NULL DEFAULT 'Pending',
            validation_result TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Reimbursement records
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reimbursements (
            reimbursement_id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id TEXT NOT NULL,
            request_id INTEGER,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            currency TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Submitted',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (request_id)
                REFERENCES travel_requests(request_id)
        )
    """)

    # Employee records
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            employee_id TEXT PRIMARY KEY,
            employee_name TEXT NOT NULL,
            department TEXT,
            country TEXT,
            status TEXT DEFAULT 'Active',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def get_all_travel_requests():
    connection = get_connection()

    rows = connection.execute("""
        SELECT * FROM travel_requests
        ORDER BY created_at DESC
    """).fetchall()

    connection.close()

    return [dict(row) for row in rows]


def get_all_reimbursements():
    connection = get_connection()

    rows = connection.execute("""
        SELECT * FROM reimbursements
        ORDER BY created_at DESC
    """).fetchall()

    connection.close()

    return [dict(row) for row in rows]

def create_travel_request(
    employee_id,
    destination,
    country,
    amount,
    purpose,
    travel_date=None,
    validation_result=None
):
    connection = get_connection()

    cursor = connection.execute("""
        INSERT INTO travel_requests (
            employee_id,
            destination,
            country,
            amount,
            purpose,
            travel_date,
            status,
            validation_result
        )
        VALUES (?, ?, ?, ?, ?, ?, 'Pending', ?)
    """, (
        employee_id,
        destination,
        country,
        amount,
        purpose,
        travel_date,
        validation_result
    ))

    request_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return request_id
