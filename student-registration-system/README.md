# Student Registration System

A full-stack student registration web application built with Flask, SQLite, HTML, CSS, and JavaScript.

## Features

- Dashboard with registration statistics and recent entries
- Student registration form with server-side and client-side validation
- Students listing with search and course filtering
- Student detail page with edit functionality
- Delete student record with confirmation prompt
- Flash messaging for success and error feedback

## Tech Stack

- Backend: Python + Flask
- Database: SQLite
- Frontend: HTML5, CSS3, JavaScript

## Prerequisites

- Python 3.10+
- pip

## Installation

1. Navigate to the project folder:
   ```bash
   cd student-registration-system
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Optional for production: set a strong secret key.
   - Windows PowerShell:
     ```powershell
     $env:FLASK_SECRET_KEY="replace-with-strong-random-value"
     ```

## How to Run

```bash
python app.py
```

Then open your browser at:

- `http://127.0.0.1:5000/`
- `http://127.0.0.1:5000/register`
- `http://127.0.0.1:5000/students`

## Project Structure

```text
student-registration-system/
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── register.html
│   ├── students.html
│   └── student_detail.html
└── instance/
    └── students.db
```

## Screenshots

- Dashboard: _Add screenshot here_
- Register page: _Add screenshot here_
- Students list page: _Add screenshot here_

## License

MIT (or your preferred license)
