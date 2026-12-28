import os
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(
    os.environ.get("DATABASE_PATH", "data/lending.db")
)


def get_db():
    DATABASE_PATH.parent.mkdir(
        parents=True, exist_ok=True
    )

    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = get_db()

    try:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL CHECK (
                    role IN ('admin', 'officer', 'borrower')
                )
            );

            CREATE TABLE IF NOT EXISTS borrowers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER UNIQUE NOT NULL,
                full_name TEXT NOT NULL,
                identity_reference TEXT UNIQUE NOT NULL,
                email TEXT NOT NULL,
                bank_reference TEXT NOT NULL,
                monthly_income REAL NOT NULL,
                is_sample INTEGER NOT NULL DEFAULT 1
                    CHECK (is_sample = 1),
                FOREIGN KEY (user_id) REFERENCES users(id)
            );

            CREATE TABLE IF NOT EXISTS loans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                borrower_id INTEGER NOT NULL,
                amount REAL NOT NULL CHECK (amount > 0),
                outstanding_balance REAL NOT NULL
                    CHECK (outstanding_balance >= 0),
                status TEXT NOT NULL CHECK (
                    status IN ('pending', 'active', 'repaid')
                ),
                FOREIGN KEY (borrower_id)
                    REFERENCES borrowers(id)
            );

            CREATE TABLE IF NOT EXISTS repayments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                loan_id INTEGER NOT NULL,
                amount REAL NOT NULL CHECK (amount > 0),
                payment_date TEXT NOT NULL,
                FOREIGN KEY (loan_id) REFERENCES loans(id)
            );
        """)

        conn.commit()

    finally:
        conn.close()
