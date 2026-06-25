"""Smoke tests for the Student Registration System (TASK-006).

Run with:  pytest tests/test_smoke.py -v
"""
import os
import sys
import tempfile

import pytest

# Ensure project root is on the path when running from tests/ directly
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture()
def app():
    """Create a fresh Flask app backed by a temporary SQLite database."""
    # Point Config at a temp DB so tests never touch the real data file
    tmp = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
    tmp.close()

    os.environ["DATABASE_PATH"] = tmp.name
    os.environ["FLASK_SECRET_KEY"] = "test-secret-key-not-for-production"

    # Import *after* env vars are set so Config picks them up
    from app import app as flask_app

    flask_app.config["TESTING"] = True
    flask_app.config["WTF_CSRF_ENABLED"] = False

    with flask_app.app_context():
        from database import init_db
        init_db()

    yield flask_app

    os.unlink(tmp.name)


@pytest.fixture()
def client(app):
    return app.test_client()


# ---------------------------------------------------------------------------
# Happy-path smoke tests
# ---------------------------------------------------------------------------

class TestAppStartup:
    def test_app_created(self, app):
        assert app is not None

    def test_secret_key_set(self, app):
        assert app.secret_key == "test-secret-key-not-for-production"

    def test_config_courses_non_empty(self, app):
        from config import Config
        assert len(Config.COURSES) > 0


class TestRoutes:
    def test_home_redirects_or_ok(self, client):
        rv = client.get("/")
        assert rv.status_code in (200, 302)

    def test_register_page_loads(self, client):
        rv = client.get("/register")
        assert rv.status_code == 200

    def test_students_page_loads(self, client):
        rv = client.get("/students")
        assert rv.status_code == 200

    def test_unknown_route_returns_404(self, client):
        rv = client.get("/nonexistent-page-xyz")
        assert rv.status_code == 404


class TestRegistration:
    def test_register_student_success(self, client):
        rv = client.post("/register", data={
            "first_name": "Jane",
            "last_name": "Doe",
            "email": "jane.doe@example.com",
            "date_of_birth": "2000-01-15",
            "course": "Computer Science",
            "enrollment_date": "2026-06-24",
            "phone": "5551234567",
        }, follow_redirects=True)
        assert rv.status_code == 200

    def test_register_missing_required_field(self, client):
        rv = client.post("/register", data={
            "first_name": "",          # required — intentionally blank
            "last_name": "Doe",
            "email": "missing@example.com",
            "date_of_birth": "2000-01-15",
            "course": "Computer Science",
            "enrollment_date": "2026-06-24",
        }, follow_redirects=True)
        # Should stay on register page with a validation error, not 500
        assert rv.status_code == 200

    def test_register_duplicate_email(self, client):
        data = {
            "first_name": "Dup",
            "last_name": "User",
            "email": "dup@example.com",
            "date_of_birth": "2000-01-15",
            "course": "Computer Science",
            "enrollment_date": "2026-06-24",
        }
        client.post("/register", data=data, follow_redirects=True)
        rv = client.post("/register", data=data, follow_redirects=True)
        # Duplicate email should show error, not 500
        assert rv.status_code == 200


class TestConfig:
    def test_env_file_example_exists(self):
        path = os.path.join(os.path.dirname(__file__), "..", ".env.example")
        assert os.path.isfile(path), ".env.example must exist"

    def test_config_log_path_defined(self):
        from config import Config
        assert Config.LOG_PATH

    def test_config_database_path_defined(self):
        from config import Config
        assert Config.DATABASE_PATH


class TestSearch:
    def _register(self, client, **kwargs):
        defaults = {
            "first_name": "Jane", "last_name": "Smith",
            "email": "jane.smith@example.com",
            "date_of_birth": "1990-05-15", "course": "Computer Science",
            "enrollment_date": "2026-06-24", "phone": "5559876543",
        }
        defaults.update(kwargs)
        client.post("/register", data=defaults, follow_redirects=True)

    def test_search_by_first_name(self, client):
        self._register(client, first_name="Zephyr", email="z@example.com")
        rv = client.get("/students?q=Zephyr")
        assert b"Zephyr" in rv.data

    def test_search_by_last_name(self, client):
        self._register(client, last_name="Nakamura", email="n@example.com")
        rv = client.get("/students?q=Nakamura")
        assert b"Nakamura" in rv.data

    def test_search_by_email(self, client):
        self._register(client, email="unique123@example.com")
        rv = client.get("/students?q=unique123")
        assert b"unique123" in rv.data

    def test_search_by_course(self, client):
        self._register(client, course="Mathematics", email="math@example.com")
        rv = client.get("/students?q=Mathematics")
        assert b"Mathematics" in rv.data

    def test_search_by_phone(self, client):
        self._register(client, phone="9998887777", email="ph@example.com")
        rv = client.get("/students?q=9998887777")
        assert b"9998887777" in rv.data

    def test_search_by_date_of_birth(self, client):
        self._register(client, date_of_birth="1985-12-31", email="dob@example.com")
        rv = client.get("/students?q=1985-12-31")
        assert b"1985-12-31" in rv.data

    def test_search_no_results_message(self, client):
        rv = client.get("/students?q=ZZZNOMATCH999")
        assert b"No students match your search." in rv.data

    def test_search_empty_returns_all(self, client):
        self._register(client, email="all@example.com")
        rv = client.get("/students?q=")
        assert rv.status_code == 200

    def test_search_input_length_cap(self, client):
        long_query = "a" * 500
        rv = client.get(f"/students?q={long_query}")
        assert rv.status_code == 200
