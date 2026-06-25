# Student Registration System

A full-stack web application for managing student registrations. Built with an HTML/CSS/JS frontend, a Python Flask backend, and a local SQLite database — no cloud services required.

---

## Features

- Register new students with name, email, course, date of birth, phone, and enrollment date
- View all registered students in a searchable, sortable table
- View and edit individual student records
- Delete students with confirmation prompt
- Dashboard showing total count, active courses, and recent registrations
- Flash messages for success / error feedback
- Fully responsive design
- Input validation on both client (HTML5) and server (Flask) sides
- SQL-injection-safe parameterized queries throughout

---

## Tech Stack

| Layer     | Technology                      |
|-----------|---------------------------------|
| Frontend  | HTML5, CSS3, Vanilla JavaScript |
| Backend   | Python 3.10+, Flask 3.x         |
| Database  | SQLite (via Python `sqlite3`)   |

---

## Prerequisites

- **Python 3.10 or higher** — [Download from python.org](https://www.python.org/downloads/)  
  During installation on Windows, check **"Add Python to PATH"**.

---

## Installation

### 1. Clone or download the project

```bash
# If using git
git clone <repository-url>
cd student-registration-system

# Or simply navigate to the project folder in your terminal
cd "path\to\student-registration-system"
```

### 2. (Optional but recommended) Create a virtual environment

```bash
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

This installs:

| Package  | Version  | Purpose              |
|----------|----------|----------------------|
| Flask    | >=3.0.0  | Web framework / routing |

---

## Running the Application

```bash
python app.py
```

The server starts at **http://127.0.0.1:5000**

Open that URL in your browser. The SQLite database (`instance/students.db`) is created automatically on first run.

---

## Available URLs

| URL                          | Description               |
|------------------------------|---------------------------|
| `http://127.0.0.1:5000/`     | Dashboard                 |
| `http://127.0.0.1:5000/register` | Register a new student |
| `http://127.0.0.1:5000/students` | View all students      |
| `http://127.0.0.1:5000/students/<id>` | View/edit a student |

---

## Project Structure

```
student-registration-system/
├── app.py                  # Flask application — routes & logic
├── database.py             # SQLite helpers (CRUD operations)
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── static/
│   ├── css/
│   │   └── style.css       # Stylesheet
│   └── js/
│       └── main.js         # Client-side validation & UX
├── templates/
│   ├── base.html           # Shared layout (navbar, flash messages)
│   ├── index.html          # Dashboard
│   ├── register.html       # Registration form
│   ├── students.html       # Students list with search
│   ├── student_detail.html # View / edit a single student
│   └── 404.html            # Custom 404 page
└── instance/
    └── students.db         # SQLite database (auto-created)
```

---

## Environment Variables

| Variable          | Default          | Description                          |
|-------------------|------------------|--------------------------------------|
| `FLASK_SECRET_KEY`| Random (dev only)| Session secret — **set this in production** |

```bash
# Windows PowerShell
$env:FLASK_SECRET_KEY = "your-strong-random-secret"

# macOS / Linux
export FLASK_SECRET_KEY="your-strong-random-secret"
```

---

## Security Notes

- All SQL queries use parameterized statements (no string concatenation).
- Jinja2 auto-escaping is enabled — all template output is HTML-escaped.
- Server-side input validation runs on every form submission.
- `SECRET_KEY` is randomized per-process in development; always set a fixed value for production.

---

## Suggested Next Steps

- Add user authentication (Flask-Login + password hashing with bcrypt)
- Add CSV/Excel export of the student list
- Add pagination for large student lists
- Add course management (separate courses table with FK relationships)
- Add grade tracking per student per course
- Deploy to a local network using `host="0.0.0.0"` for LAN access

---

## License

MIT License — free to use and modify.
