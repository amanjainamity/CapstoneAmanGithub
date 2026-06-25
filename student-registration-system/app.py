import os
import re
import secrets
import sqlite3
from pathlib import Path

from flask import Flask, flash, redirect, render_template, request, url_for

from database import (
    create_student,
    delete_student,
    get_dashboard_stats,
    get_student_by_id,
    get_students,
    init_db,
    update_student,
)

BASE_DIR = Path(__file__).resolve().parent
INSTANCE_DIR = BASE_DIR / "instance"
SECRET_FILE = INSTANCE_DIR / ".secret_key"


def get_secret_key() -> str:
    """Use environment secret key, or persist a generated key for local dev."""
    env_key = os.getenv("FLASK_SECRET_KEY")
    if env_key:
        return env_key

    INSTANCE_DIR.mkdir(parents=True, exist_ok=True)
    if SECRET_FILE.exists():
        return SECRET_FILE.read_text(encoding="utf-8").strip()

    generated_key = secrets.token_hex(32)
    SECRET_FILE.write_text(generated_key, encoding="utf-8")
    return generated_key


app = Flask(__name__, instance_path=str(INSTANCE_DIR))
app.config["SECRET_KEY"] = get_secret_key()


EMAIL_REGEX = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
PHONE_REGEX = re.compile(r"^[0-9+\-()\s]{7,20}$")


def normalize_form_data(form: dict[str, str]) -> dict[str, str]:
    return {
        "first_name": form.get("first_name", "").strip(),
        "last_name": form.get("last_name", "").strip(),
        "email": form.get("email", "").strip().lower(),
        "date_of_birth": form.get("date_of_birth", "").strip(),
        "course": form.get("course", "").strip(),
        "enrollment_date": form.get("enrollment_date", "").strip(),
        "phone": form.get("phone", "").strip(),
    }


def validate_student_data(data: dict[str, str]) -> list[str]:
    errors: list[str] = []

    if not data["first_name"]:
        errors.append("First name is required.")
    if not data["last_name"]:
        errors.append("Last name is required.")
    if not data["email"]:
        errors.append("Email is required.")

    if data["email"] and not EMAIL_REGEX.match(data["email"]):
        errors.append("Please provide a valid email address.")

    if data["phone"] and not PHONE_REGEX.match(data["phone"]):
        errors.append("Phone number contains invalid characters.")

    return errors


@app.route("/")
def index():
    stats = get_dashboard_stats()
    recent_students = get_students()[:5]
    return render_template("index.html", stats=stats, recent_students=recent_students)


@app.route("/register", methods=["GET", "POST"])
def register_student():
    if request.method == "POST":
        data = normalize_form_data(request.form)
        errors = validate_student_data(data)

        if errors:
            for error in errors:
                flash(error, "error")
            return render_template("register.html", form_data=data)

        try:
            create_student(data)
            flash("Student registered successfully.", "success")
            return redirect(url_for("students_list"))
        except sqlite3.IntegrityError:
            flash("This email is already registered.", "error")
            return render_template("register.html", form_data=data)

    return render_template("register.html", form_data={})


@app.route("/students")
def students_list():
    search = request.args.get("q", "").strip()
    course = request.args.get("course", "").strip()
    students = get_students(search=search, course=course)
    return render_template("students.html", students=students, search=search, course=course)


@app.route("/students/<int:student_id>")
def student_detail(student_id: int):
    student = get_student_by_id(student_id)
    if not student:
        flash("Student not found.", "error")
        return redirect(url_for("students_list"))
    return render_template("student_detail.html", student=student)


@app.route("/students/<int:student_id>/edit", methods=["POST"])
def edit_student(student_id: int):
    student = get_student_by_id(student_id)
    if not student:
        flash("Student not found.", "error")
        return redirect(url_for("students_list"))

    data = normalize_form_data(request.form)
    errors = validate_student_data(data)
    if errors:
        for error in errors:
            flash(error, "error")
        return redirect(url_for("student_detail", student_id=student_id))

    try:
        update_student(student_id, data)
        flash("Student updated successfully.", "success")
    except sqlite3.IntegrityError:
        flash("This email is already registered to another student.", "error")

    return redirect(url_for("student_detail", student_id=student_id))


@app.route("/students/<int:student_id>/delete", methods=["POST"])
def remove_student(student_id: int):
    student = get_student_by_id(student_id)
    if not student:
        flash("Student not found.", "error")
    else:
        delete_student(student_id)
        flash("Student deleted successfully.", "success")

    return redirect(url_for("students_list"))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
