import logging
import os
from logging.handlers import RotatingFileHandler

from flask import (
    Flask, render_template, request, redirect,
    url_for, flash, abort
)

from config import Config
from database import (
    init_db, create_student, get_all_students,
    get_student_by_id, update_student, delete_student,
    count_students, get_courses
)

app = Flask(__name__)
app.config.from_object(Config)
app.secret_key = Config.SECRET_KEY

# ---------------------------------------------------------------------------
# Structured file logging (TASK-004)
# ---------------------------------------------------------------------------
os.makedirs(os.path.dirname(Config.LOG_PATH), exist_ok=True)
_handler = RotatingFileHandler(Config.LOG_PATH, maxBytes=1_000_000, backupCount=3)
_handler.setLevel(logging.WARNING)
_handler.setFormatter(logging.Formatter(
    "%(asctime)s %(levelname)s %(module)s: %(message)s"
))
app.logger.addHandler(_handler)
app.logger.setLevel(logging.WARNING)


# ---------------------------------------------------------------------------
# Initialise the database on startup
# ---------------------------------------------------------------------------
with app.app_context():
    init_db()


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

COURSES = Config.COURSES


def _validate_student_form(form):
    """Return a list of validation error messages (empty = OK)."""
    errors = []
    if not form.get("first_name", "").strip():
        errors.append("First name is required.")
    if not form.get("last_name", "").strip():
        errors.append("Last name is required.")
    email = form.get("email", "").strip()
    if not email or "@" not in email:
        errors.append("A valid email address is required.")
    if not form.get("enrollment_date", "").strip():
        errors.append("Enrollment date is required.")
    return errors


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.route("/")
def index():
    total = count_students()
    courses = get_courses()
    recent = get_all_students()[:5]
    return render_template("index.html", total=total,
                           courses=courses, recent=recent)


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        errors = _validate_student_form(request.form)
        if errors:
            for e in errors:
                flash(e, "danger")
            return render_template("register.html",
                                   courses=COURSES,
                                   form_data=request.form)
        try:
            create_student(
                first_name=request.form["first_name"].strip(),
                last_name=request.form["last_name"].strip(),
                email=request.form["email"].strip().lower(),
                date_of_birth=request.form.get("date_of_birth", "").strip() or None,
                course=request.form.get("course", "").strip() or None,
                enrollment_date=request.form["enrollment_date"].strip(),
                phone=request.form.get("phone", "").strip() or None,
            )
            flash("Student registered successfully!", "success")
            return redirect(url_for("students"))
        except Exception as exc:
            if "UNIQUE constraint failed" in str(exc):
                flash("A student with that email already exists.", "danger")
            else:
                flash("An unexpected error occurred. Please try again.", "danger")
            return render_template("register.html",
                                   courses=COURSES,
                                   form_data=request.form)

    return render_template("register.html", courses=COURSES, form_data={})


@app.route("/students")
def students():
    search = request.args.get("q", "").strip()[:200]
    all_students = get_all_students(search if search else None)
    return render_template("students.html",
                           students=all_students, search=search)


@app.route("/students/<int:student_id>")
def student_detail(student_id):
    student = get_student_by_id(student_id)
    if student is None:
        abort(404)
    return render_template("student_detail.html",
                           student=student, courses=COURSES)


@app.route("/students/<int:student_id>/edit", methods=["POST"])
def edit_student(student_id):
    student = get_student_by_id(student_id)
    if student is None:
        abort(404)

    errors = _validate_student_form(request.form)
    if errors:
        for e in errors:
            flash(e, "danger")
        return render_template("student_detail.html",
                               student=dict(student) | dict(request.form),
                               courses=COURSES)
    try:
        update_student(
            student_id=student_id,
            first_name=request.form["first_name"].strip(),
            last_name=request.form["last_name"].strip(),
            email=request.form["email"].strip().lower(),
            date_of_birth=request.form.get("date_of_birth", "").strip() or None,
            course=request.form.get("course", "").strip() or None,
            enrollment_date=request.form["enrollment_date"].strip(),
            phone=request.form.get("phone", "").strip() or None,
        )
        flash("Student record updated successfully!", "success")
    except Exception as exc:
        if "UNIQUE constraint failed" in str(exc):
            flash("Another student with that email already exists.", "danger")
        else:
            flash("An unexpected error occurred. Please try again.", "danger")

    return redirect(url_for("student_detail", student_id=student_id))


@app.route("/students/<int:student_id>/delete", methods=["POST"])
def delete_student_route(student_id):
    student = get_student_by_id(student_id)
    if student is None:
        abort(404)
    delete_student(student_id)
    flash(f"Student {student['first_name']} {student['last_name']} deleted.", "info")
    return redirect(url_for("students"))


# ---------------------------------------------------------------------------
# Error handlers
# ---------------------------------------------------------------------------

@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
