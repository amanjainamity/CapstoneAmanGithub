import sqlite3
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent
INSTANCE_DIR = BASE_DIR / "instance"
DB_PATH = INSTANCE_DIR / "students.db"


def get_connection() -> sqlite3.Connection:
    """Create a SQLite connection with row access by column name."""
    INSTANCE_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """Initialize the database schema if it does not exist."""
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                date_of_birth TEXT,
                course TEXT,
                enrollment_date TEXT,
                phone TEXT
            )
            """
        )


def create_student(data: dict[str, Any]) -> int:
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO students (
                first_name,
                last_name,
                email,
                date_of_birth,
                course,
                enrollment_date,
                phone
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["first_name"],
                data["last_name"],
                data["email"],
                data.get("date_of_birth") or None,
                data.get("course") or None,
                data.get("enrollment_date") or None,
                data.get("phone") or None,
            ),
        )
        return int(cursor.lastrowid)


def get_students(search: str = "", course: str = "") -> list[sqlite3.Row]:
    query = "SELECT * FROM students WHERE 1=1"
    params: list[Any] = []

    if search:
        query += " AND (first_name LIKE ? OR last_name LIKE ? OR email LIKE ?)"
        wildcard_search = f"%{search}%"
        params.extend([wildcard_search, wildcard_search, wildcard_search])

    if course:
        query += " AND course LIKE ?"
        params.append(f"%{course}%")

    query += " ORDER BY id DESC"

    with get_connection() as conn:
        cursor = conn.execute(query, params)
        return cursor.fetchall()


def get_student_by_id(student_id: int) -> sqlite3.Row | None:
    with get_connection() as conn:
        cursor = conn.execute("SELECT * FROM students WHERE id = ?", (student_id,))
        return cursor.fetchone()


def update_student(student_id: int, data: dict[str, Any]) -> None:
    with get_connection() as conn:
        conn.execute(
            """
            UPDATE students
            SET first_name = ?,
                last_name = ?,
                email = ?,
                date_of_birth = ?,
                course = ?,
                enrollment_date = ?,
                phone = ?
            WHERE id = ?
            """,
            (
                data["first_name"],
                data["last_name"],
                data["email"],
                data.get("date_of_birth") or None,
                data.get("course") or None,
                data.get("enrollment_date") or None,
                data.get("phone") or None,
                student_id,
            ),
        )


def delete_student(student_id: int) -> None:
    with get_connection() as conn:
        conn.execute("DELETE FROM students WHERE id = ?", (student_id,))


def get_dashboard_stats() -> dict[str, int]:
    with get_connection() as conn:
        total_students = conn.execute("SELECT COUNT(*) AS count FROM students").fetchone()["count"]
        unique_courses = conn.execute(
            "SELECT COUNT(DISTINCT course) AS count FROM students WHERE course IS NOT NULL AND course != ''"
        ).fetchone()["count"]

    return {
        "total_students": int(total_students),
        "unique_courses": int(unique_courses),
    }
