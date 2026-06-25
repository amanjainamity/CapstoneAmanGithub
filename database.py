import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "instance", "students.db")


def get_connection():
    """Return a database connection with Row factory for dict-like access."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    """Create database tables if they do not exist."""
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id                INTEGER PRIMARY KEY AUTOINCREMENT,
                first_name        TEXT    NOT NULL,
                last_name         TEXT    NOT NULL,
                email             TEXT    UNIQUE NOT NULL,
                date_of_birth     TEXT,
                course            TEXT,
                enrollment_date   TEXT    NOT NULL,
                phone             TEXT
            )
        """)
        conn.commit()


# ---------------------------------------------------------------------------
# CRUD helpers
# ---------------------------------------------------------------------------

def create_student(first_name, last_name, email, date_of_birth,
                   course, enrollment_date, phone):
    with get_connection() as conn:
        conn.execute(
            """INSERT INTO students
               (first_name, last_name, email, date_of_birth, course, enrollment_date, phone)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (first_name, last_name, email, date_of_birth,
             course, enrollment_date, phone),
        )
        conn.commit()


def get_all_students(search=None):
    with get_connection() as conn:
        if search:
            pattern = f"%{search}%"
            rows = conn.execute(
                """SELECT * FROM students
                   WHERE first_name LIKE ? OR last_name LIKE ?
                      OR email LIKE ? OR course LIKE ?
                      OR phone LIKE ? OR date_of_birth LIKE ?
                   ORDER BY last_name, first_name""",
                (pattern, pattern, pattern, pattern, pattern, pattern),
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT * FROM students ORDER BY last_name, first_name"
            ).fetchall()
        return rows


def get_student_by_id(student_id):
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM students WHERE id = ?", (student_id,)
        ).fetchone()


def update_student(student_id, first_name, last_name, email,
                   date_of_birth, course, enrollment_date, phone):
    with get_connection() as conn:
        conn.execute(
            """UPDATE students
               SET first_name=?, last_name=?, email=?, date_of_birth=?,
                   course=?, enrollment_date=?, phone=?
               WHERE id=?""",
            (first_name, last_name, email, date_of_birth,
             course, enrollment_date, phone, student_id),
        )
        conn.commit()


def delete_student(student_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
        conn.commit()


def count_students():
    with get_connection() as conn:
        return conn.execute("SELECT COUNT(*) FROM students").fetchone()[0]


def get_courses():
    """Return distinct course names for dropdowns."""
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT DISTINCT course FROM students WHERE course IS NOT NULL AND course != '' ORDER BY course"
        ).fetchall()
        return [row[0] for row in rows]
