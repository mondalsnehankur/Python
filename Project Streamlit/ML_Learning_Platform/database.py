import sqlite3
import json
from datetime import date, datetime, timedelta
from pathlib import Path

DB_PATH = Path(__file__).with_name("ml_learning.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS completed_lessons (
                lesson_id TEXT PRIMARY KEY,
                completed_at TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS quiz_attempts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT NOT NULL,
                score INTEGER NOT NULL,
                total INTEGER NOT NULL,
                percentage REAL NOT NULL,
                answers TEXT,
                attempted_at TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS study_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT NOT NULL,
                minutes INTEGER NOT NULL,
                studied_on TEXT NOT NULL
            )
        """)

def get_completed_lessons():
    with get_connection() as conn:
        rows = conn.execute("SELECT lesson_id FROM completed_lessons").fetchall()
    return {row["lesson_id"] for row in rows}

def mark_lesson_complete(lesson_id):
    with get_connection() as conn:
        conn.execute(
            "INSERT OR IGNORE INTO completed_lessons (lesson_id, completed_at) VALUES (?, ?)",
            (lesson_id, datetime.now().isoformat(timespec="seconds"))
        )

def save_quiz_attempt(topic, score, total, answers):
    percentage = (score / total * 100) if total else 0
    with get_connection() as conn:
        conn.execute(
            """INSERT INTO quiz_attempts
               (topic, score, total, percentage, answers, attempted_at)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (topic, score, total, percentage, json.dumps(answers),
             datetime.now().isoformat(timespec="seconds"))
        )

def get_quiz_attempts():
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM quiz_attempts ORDER BY attempted_at"
        ).fetchall()

def save_study_session(topic, minutes):
    if minutes <= 0:
        return
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO study_sessions (topic, minutes, studied_on) VALUES (?, ?, ?)",
            (topic, minutes, date.today().isoformat())
        )

def get_study_sessions():
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM study_sessions ORDER BY studied_on"
        ).fetchall()

def get_dashboard_stats(total_lessons):
    completed = len(get_completed_lessons())
    attempts = get_quiz_attempts()
    sessions = get_study_sessions()
    total_minutes = sum(row["minutes"] for row in sessions)
    avg_score = (
        sum(row["percentage"] for row in attempts) / len(attempts)
        if attempts else 0
    )
    return {
        "completed": completed,
        "total_lessons": total_lessons,
        "completion": completed / total_lessons * 100 if total_lessons else 0,
        "attempts": len(attempts),
        "avg_score": avg_score,
        "study_minutes": total_minutes
    }

def get_recent_activity(days=7):
    start = (date.today() - timedelta(days=days - 1)).isoformat()
    with get_connection() as conn:
        return conn.execute(
            """SELECT studied_on, SUM(minutes) AS minutes
               FROM study_sessions WHERE studied_on >= ?
               GROUP BY studied_on ORDER BY studied_on""",
            (start,)
        ).fetchall()
