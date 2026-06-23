import os
import sqlite3

from flask import g

DATABASE = os.path.join(os.path.dirname(__file__), "..", "expense_tracker.db")


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def init_db():
    conn = sqlite3.connect(DATABASE)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            name          TEXT    NOT NULL,
            email         TEXT    NOT NULL UNIQUE,
            password_hash TEXT    NOT NULL,
            created_at    TEXT    DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS expenses (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id    INTEGER NOT NULL REFERENCES users(id),
            title      TEXT    NOT NULL,
            amount     REAL    NOT NULL,
            category   TEXT    NOT NULL,
            date       TEXT    NOT NULL,
            note       TEXT,
            created_at TEXT    DEFAULT CURRENT_TIMESTAMP
        );
    """)
    conn.commit()
    conn.close()


def seed_db():
    from werkzeug.security import generate_password_hash

    conn = sqlite3.connect(DATABASE)
    conn.execute("PRAGMA foreign_keys = ON")

    users = [
        ("Priya Sharma", "priya@example.com", generate_password_hash("password123")),
        ("Rohan Mehta",  "rohan@example.com", generate_password_hash("password123")),
    ]
    conn.executemany(
        "INSERT OR IGNORE INTO users (name, email, password_hash) VALUES (?, ?, ?)",
        users,
    )

    expenses = [
        (1, "Lunch at Subway",       320.00, "Food",   "2026-06-20", ""),
        (1, "Metro card recharge",   200.00, "Travel", "2026-06-19", ""),
        (1, "Electricity bill",     1850.00, "Bills",  "2026-06-18", "June bill"),
        (1, "Groceries — DMart",    2400.00, "Food",   "2026-06-17", ""),
        (1, "Ola cab to airport",   1100.00, "Travel", "2026-06-15", ""),
        (2, "Netflix subscription",  649.00, "Bills",  "2026-06-21", ""),
        (2, "Dinner — Zomato",       750.00, "Food",   "2026-06-20", ""),
    ]
    conn.executemany(
        "INSERT INTO expenses (user_id, title, amount, category, date, note) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        expenses,
    )
    conn.commit()
    conn.close()


def get_user_by_email(email):
    conn = get_db()
    return conn.execute(
        "SELECT id, name, email FROM users WHERE email = ?", (email,)
    ).fetchone()


def create_user(name, email, password_hash):
    conn = get_db()
    conn.execute(
        "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
        (name, email, password_hash),
    )
    conn.commit()
