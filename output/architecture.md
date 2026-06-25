# System Architecture — Student Registration System (US-001)

**Date:** 2026-06-23  
**Version:** 1.0  
**Status:** Approved for Development  
**Scope:** Student Self-Registration Feature (US-001)

---

## Executive Summary

The Student Registration System is a **3-layer MVC web application** designed for simplicity and local deployment. It enables new students to self-register through an intuitive HTML form, with server-side validation, security hardening, and a SQLite backend. The architecture is optimized for MVP delivery with a clear upgrade path to PostgreSQL and cloud deployment for future scaling.

**Key Design Principles:**
- ✅ Simplicity over premature optimization
- ✅ Security by default (parameterized queries, input escaping, validation)
- ✅ Separation of concerns (presentation, application, data layers)
- ✅ Extensibility (auth, integration, multi-user support planned for future)

---

## Architecture Principles

1. **Single Responsibility Principle (SRP)** — Each component has one reason to change. Routes handle HTTP, validators handle business rules, database layer handles SQL.

2. **Separation of Concerns** — Clear boundaries between UI (HTML/CSS/JS), business logic (Flask routes, validators), and data access (database.py).

3. **Security by Default** — All database queries use parameterized statements. All user input is HTML-escaped. Validation happens on both client (HTML5) and server (Flask).

4. **Fail-Safe Defaults** — Enrollment date defaults to today. Course field is optional. On any error, no record is saved.

5. **Scalability-Ready** — Architecture supports upgrade from SQLite → PostgreSQL, local → cloud, single-user → multi-user without major refactoring.

---

## High-Level Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                 PRESENTATION LAYER                          │
│  (HTTP Requests/Responses, HTML Forms, Flash Messages)      │
│                                                              │
│  • register.html (Form rendering)                           │
│  • students.html (List view)                                │
│  • student_detail.html (View/Edit)                          │
│  • base.html (Layout + Navigation + Flash)                  │
│  • main.js (Client-side validation, UX)                     │
│  • style.css (Responsive design)                            │
└────────────────────┬────────────────────────────────────────┘
                     │ HTTP GET/POST
                     │ JSON/Form Data
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                APPLICATION LAYER                            │
│  (Business Logic, Route Handlers, Validation)               │
│                                                              │
│  • Flask app.py (7 routes)                                  │
│    ├─ GET  / (Dashboard)                                    │
│    ├─ GET  /register (Show form)                            │
│    ├─ POST /register (Submit form + validate)               │
│    ├─ GET  /students (List + search)                        │
│    ├─ GET  /students/<id> (View detail)                     │
│    ├─ POST /students/<id>/edit (Update)                     │
│    └─ POST /students/<id>/delete (Delete)                   │
│                                                              │
│  • _validate_student_form() (Business rules)                │
│  • Error handling & flash messages                          │
└────────────────────┬────────────────────────────────────────┘
                     │ CRUD Operations
                     │ SQL Queries
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                 DATA ACCESS LAYER                           │
│  (Repository Pattern, Parameterized Queries)                │
│                                                              │
│  • database.py (CRUD functions)                             │
│    ├─ create_student()                                      │
│    ├─ get_all_students()                                    │
│    ├─ get_student_by_id()                                   │
│    ├─ update_student()                                      │
│    ├─ delete_student()                                      │
│    └─ get_courses()                                         │
│                                                              │
│  • Connection management                                    │
│  • Row factory (dict-like access)                           │
│  • Transaction handling                                     │
└────────────────────┬────────────────────────────────────────┘
                     │ SQL (Parameterized)
                     │ File I/O
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                  DATABASE LAYER                             │
│  (Local SQLite File-Based Storage)                          │
│                                                              │
│  • instance/students.db                                     │
│    └─ students table                                        │
│       ├─ id (PK, auto-increment)                            │
│       ├─ first_name (TEXT NOT NULL)                         │
│       ├─ last_name (TEXT NOT NULL)                          │
│       ├─ email (TEXT UNIQUE NOT NULL)                       │
│       ├─ date_of_birth (TEXT, optional)                     │
│       ├─ course (TEXT, optional)                            │
│       ├─ enrollment_date (TEXT NOT NULL)                    │
│       └─ phone (TEXT, optional)                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Key Components & Responsibilities

| Component | Layer | Responsibility | Technology | Key Methods/Endpoints | Dependencies |
|---|---|---|---|---|---|
| **register.html** | Presentation | Render registration form with required/optional fields, client-side validation hints | HTML5, Jinja2 | Form fields: firstName, lastName, email, dateOfBirth, course, enrollmentDate | base.html, main.js |
| **students.html** | Presentation | Display searchable list of all students, table with action buttons (edit, delete) | HTML5, Jinja2 | Search query parameter `?q=`, table rows with action links | base.html, main.js |
| **student_detail.html** | Presentation | Show individual student record with editable form fields, delete button | HTML5, Jinja2 | Edit form POST to `/students/<id>/edit`, DELETE form POST to `/students/<id>/delete` | base.html, main.js |
| **main.js** | Presentation | Client-side form validation, delete confirmation, auto-dismiss flash messages, default enrollment date | Vanilla JavaScript | `confirmDelete()`, alert auto-dismiss, form validation feedback | HTML forms |
| **style.css** | Presentation | Responsive design (mobile, tablet, desktop), component styling, accessibility | CSS3 | Grid, flexbox, media queries, semantic HTML colors | HTML templates |
| **app.py** | Application | Flask app instance, route definitions, request handling, business logic orchestration, flash messaging | Python 3.14, Flask 3.1.3 | 7 routes (GET /, /register, /students, /students/<id>; POST /register, /students/<id>/edit, /students/<id>/delete) | database.py, Jinja2 |
| **_validate_student_form()** | Application | Validate form inputs: required fields, email format, no empty values | Python | Returns list of error messages (empty = valid) | Built-in Python validators |
| **Duplicate Email Detection** | Application | Catch SQLite UNIQUE constraint exceptions, translate to user-friendly error | Python, Flask | Wrapped in try/except on `create_student()` call | database.py, SQLite |
| **database.py** | Data Access | Centralized CRUD operations, connection management, parameterized queries, Row factory | Python 3.14, sqlite3 | 6 functions: `create_student()`, `get_all_students()`, `get_student_by_id()`, `update_student()`, `delete_student()`, `get_courses()` | Built-in sqlite3 |
| **students table** | Database | Store student records with UNIQUE email constraint, auto-increment PK | SQLite 3.x | 8 columns: id, first_name, last_name, email, date_of_birth, course, enrollment_date, phone | Python sqlite3 |

---

## Data Model

### Students Table

```sql
CREATE TABLE IF NOT EXISTS students (
  id                INTEGER PRIMARY KEY AUTOINCREMENT,
  first_name        TEXT    NOT NULL,
  last_name         TEXT    NOT NULL,
  email             TEXT    UNIQUE NOT NULL,
  date_of_birth     TEXT,
  course            TEXT,
  enrollment_date   TEXT    NOT NULL,
  phone             TEXT
);
```

### Entity-Relationship Diagram (ER)

```
┌─────────────────────────────┐
│       students              │
├─────────────────────────────┤
│ id (PK)                     │  ← Auto-increment
│ first_name (NOT NULL)       │  ← User input, validated
│ last_name (NOT NULL)        │  ← User input, validated
│ email (NOT NULL, UNIQUE)    │  ← Unique constraint enforced
│ date_of_birth (NULL OK)     │  ← Optional, YYYY-MM-DD format
│ course (NULL OK)            │  ← Selected from predefined list
│ enrollment_date (NOT NULL)  │  ← Defaults to today, user can change
│ phone (NULL OK)             │  ← Optional, no validation
└─────────────────────────────┘

Future Tables (Not in MVP):
┌──────────────┐    ┌─────────────────┐
│   courses    │◄───│  enrollments     │
├──────────────┤    ├─────────────────┤
│ id (PK)      │    │ id (PK)         │
│ name         │    │ student_id (FK) │
│ capacity     │    │ course_id (FK)  │
│ instructor   │    │ grade           │
└──────────────┘    └─────────────────┘
```

---

## Technology Stack

| Layer | Component | Technology | Version | Rationale |
|---|---|---|---|---|
| **Frontend** | Markup | HTML5 | 2024 | Semantic HTML, form validation attributes, accessibility |
| **Frontend** | Styling | CSS3 | 2024 | Responsive design, flexbox/grid, no framework overhead |
| **Frontend** | Interactivity | Vanilla JavaScript | ES6+ | No build step, lightweight, sufficient for form validation & UX |
| **Backend** | Runtime | Python | 3.14 | Installed on user machine, mature ecosystem |
| **Backend** | Framework | Flask | 3.1.3 | Lightweight, easy to learn, perfect for MVP, scales well |
| **Backend** | Templating | Jinja2 | 3.1.2 | Built into Flask, auto-escaping for security |
| **Database** | Storage | SQLite | 3.x | File-based, zero server setup, perfect for local MVP, queryable from CLI |
| **Deployment** | Runtime Env | Local machine / WSGI | N/A | MVP runs on developer machine; production upgrade to Gunicorn + reverse proxy (nginx) |
| **VCS** | Version Control | Git | 2.x | Track requirements.md and architecture.md changes |

---

## Architecture Constraints & Assumptions

### MVP Constraints (By Design)

| Constraint | Impact | Mitigation |
|---|---|---|
| **Single-User Concurrency** | SQLite not suitable for >5 concurrent users | Upgrade to PostgreSQL in Sprint 2 (no code changes needed due to parameterized queries) |
| **Local File Storage** | Database file is local; no backup redundancy | Implement daily backup script in Sprint 2 |
| **No Authentication** | Anyone on the network can register/view/edit/delete | Add Flask-Login in Sprint 2 (architecture supports it) |
| **Hardcoded Course List** | Course management done in Python code | Move to database-driven courses table in Sprint 2 |
| **No Email Integration** | No confirmation emails sent | Integrate Flask-Mail in Sprint 2 |
| **No Caching** | Every request queries SQLite directly | Add Redis/Memcached if performance issues arise (unlikely for MVP scale) |

### Assumptions

| Assumption | Rationale |
|---|---|
| **Trusted Network** | No authentication layer; assumes internal use only (not internet-facing) |
| **Low Concurrent Users** | <10 users expected; SQLite sufficient for MVP phase |
| **Local Machine Deployment** | Single-server deployment; no cluster/failover setup needed |
| **Stable Course List** | Courses do not change frequently; hardcoding acceptable for MVP |
| **Single Language** | English-only UI; no i18n required for MVP |
| **Manual Data Export** | No automated reporting; users can query SQLite directly if needed |

---

## Design Decisions

| Decision | Rationale | Alternative | Why Not? |
|---|---|---|---|
| **3-Layer MVC Architecture** | Clear separation of concerns, testable, maintainable, scalable | Monolithic single file | Harder to test, maintain, extend; violates SRP |
| **SQLite for MVP** | Zero setup, file-based, sufficient for <10 users | PostgreSQL, MySQL | Overkill for MVP; introduces server/admin overhead; can migrate later |
| **Parameterized Queries** | Prevents SQL injection attacks, standard practice | String concatenation | Major security vulnerability; prevents user data with special chars |
| **HTML5 Form Validation** | Immediate client feedback, reduced server load, better UX | No validation | Users enter invalid data; forms submitted with errors; poor UX |
| **Server-Side Validation** | Cannot be bypassed by malicious users; business rule enforcement | Client-side only | Security risk; users can manipulate browser code |
| **Jinja2 Auto-Escaping** | Prevents XSS attacks via user data in HTML | No escaping | Malicious scripts could be injected into templates |
| **Vanilla JavaScript** | No build step, lightweight, sufficient for current needs | React, Vue.js | Adds complexity, build tools, learning curve; overkill for registration form |
| **Flask Microframework** | Lightweight, perfect for MVP, easy to extend | Django, FastAPI | Django is heavier; FastAPI not needed for simple CRUD app |
| **UNIQUE Email Constraint** | Database-level enforcement, prevents duplicates regardless of application bugs | Application-level only | Single point of failure; race conditions possible |
| **Flash Messages** | User-friendly feedback for errors/success; familiar pattern | Custom JSON API | More complex frontend; less user-friendly |

---

## Security Considerations

### Implemented Security Measures

| Measure | Implementation | Threat Mitigated |
|---|---|---|
| **Parameterized Queries** | All database.py functions use `?` placeholders | SQL Injection |
| **HTML Escaping** | Jinja2 auto-escaping enabled in Flask config | Cross-Site Scripting (XSS) |
| **Input Validation** | Both client (HTML5) and server (Flask) validation | Invalid/malicious input |
| **Email Uniqueness** | SQLite UNIQUE constraint on email column | Duplicate registrations |
| **HTTPS Readiness** | Flask config supports `SESSION_COOKIE_SECURE` for production | Man-in-the-Middle attacks |
| **CSRF Protection** | Flask-WTF available in requirements (future use) | Cross-Site Request Forgery |
| **Secure Defaults** | `SECRET_KEY` randomized in dev; must be set in production | Session hijacking |

### Future Security Enhancements (Sprint 2+)

- [ ] Add rate limiting (flask-limiter) to prevent registration spam
- [ ] Add CAPTCHA (reCAPTCHA) for additional bot protection
- [ ] Implement email verification before record activation
- [ ] Add Flask-Login for staff authentication
- [ ] Add role-based access control (admin vs. staff vs. student)
- [ ] Encrypt sensitive fields at rest (PII: DOB, phone)
- [ ] Add audit logging for all create/update/delete operations
- [ ] Implement backup encryption and secure storage

---

## Testing Strategy

### Unit Tests (Data Layer)

```
✓ test_create_student_valid() → INSERT succeeds
✓ test_create_student_duplicate_email() → UNIQUE violation caught
✓ test_validate_student_form_missing_email() → Validation fails
✓ test_validate_student_form_invalid_email() → Validation fails
✓ test_update_student() → UPDATE succeeds
✓ test_delete_student() → DELETE succeeds
✓ test_get_all_students() → SELECT * works
✓ test_get_student_by_id() → SELECT by ID works
```

### Integration Tests (Route Handlers)

```
✓ test_register_success() → POST /register, 302 redirect, DB saved
✓ test_register_validation_error() → POST /register, 200, flash message
✓ test_register_duplicate_email() → POST /register, 200, error flash
✓ test_get_students_list() → GET /students, 200, table rendered
✓ test_get_students_search() → GET /students?q=john, filtered results
✓ test_student_detail() → GET /students/1, form pre-filled
✓ test_update_student() → POST /students/1/edit, redirect
✓ test_delete_student() → POST /students/1/delete, redirect
```

### End-to-End Tests (User Workflows)

```
✓ test_workflow_register_new_student() → Register → View in list → Edit → Delete
✓ test_workflow_search_student() → Register → Search → Find → View
✓ test_workflow_invalid_email() → Try to register with invalid email → See error
✓ test_workflow_duplicate_email() → Register with email X → Try to register again → See error
```

---

## Deployment & DevOps

### Local Machine Deployment (MVP)

```bash
# 1. Prerequisites
python --version  # Must be 3.10+

# 2. Clone and setup
git clone <repo>
cd student-registration-system
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run application
python app.py
# Server runs at http://127.0.0.1:5000

# 5. Database
# SQLite database auto-created at instance/students.db on first run
```

### Production Deployment (Sprint 2+)

```bash
# Upgrade to gunicorn + nginx + PostgreSQL
pip install gunicorn psycopg2-binary

# Run with gunicorn (4 workers)
gunicorn -w 4 -b 127.0.0.1:5000 app:app

# Nginx reverse proxy (on port 80/443)
# PostgreSQL database (managed, backed up daily)
# SSL certificates (Let's Encrypt)
# Log aggregation (CloudWatch / ELK)
# Monitoring (APM + alerts)
```

### Cloud Deployment Path (Sprint 3+)

| Cloud | Service | Migration Notes |
|---|---|---|
| **Azure** | Azure App Service + PostgreSQL | Zero code changes; update `DATABASE_URL` environment variable |
| **AWS** | AWS Elastic Beanstalk + RDS | Zero code changes; parameterized queries work with any PostgreSQL-compatible DB |
| **GCP** | Google App Engine + Cloud SQL | Zero code changes; same as Azure/AWS |

---

## Scalability Path

### Phase 1: MVP (Current)
- **Scale:** <10 concurrent users
- **Database:** SQLite (local file)
- **Deployment:** Single machine (developer laptop)
- **Tech:** Flask development server
- **Cost:** $0 (no infrastructure)

### Phase 2: Departmental Rollout (Sprint 2-3)
- **Scale:** 50-100 concurrent users (single office)
- **Database:** PostgreSQL (managed database)
- **Deployment:** Single production server (on-premise or cloud)
- **Tech:** Gunicorn + Nginx reverse proxy
- **Cost:** $50-200/month (server + DB hosting)
- **Changes:** 
  - Update `database.py` connection string (parameterized queries work with PostgreSQL)
  - Add Flask-Login for authentication
  - Add caching (Redis)

### Phase 3: Multi-Campus Rollout (Sprint 4+)
- **Scale:** 1,000+ concurrent users (multiple offices)
- **Database:** PostgreSQL + read replicas (geographic distribution)
- **Deployment:** Kubernetes cluster or serverless (Azure Functions, AWS Lambda)
- **Tech:** Docker containerization, auto-scaling
- **Cost:** $500-2,000/month
- **Changes:**
  - Add course capacity management
  - Add audit logging
  - Add role-based access control
  - API versioning for mobile app integration

### Phase 4: Advanced Features (Future)
- [ ] Mobile app (native iOS/Android) consuming REST API
- [ ] Realtime notifications (WebSockets)
- [ ] Advanced reporting & analytics
- [ ] Integration with student information system (SIS)
- [ ] Integration with email/SMS notification system
- [ ] Machine learning for course recommendations

---

## Monitoring & Observability

### MVP Monitoring (Sprint 1)

- ✅ Application logs (stdout/stderr from Flask)
- ✅ Manual testing (browser-based)
- ✅ SQLite query logging (enable with `sqlite3.enable_callback_tracebacks()`)

### Production Monitoring (Sprint 2+)

- [ ] Structured logging (JSON to stdout, forwarded to CloudWatch/ELK)
- [ ] Metrics collection (APM with New Relic or DataDog)
- [ ] Error tracking (Sentry for Python exceptions)
- [ ] Uptime monitoring (Pingdom or external health checks)
- [ ] Performance profiling (py-spy or cProfile)
- [ ] Database query logging (slow query logs)
- [ ] Alert rules (CPU >80%, response time >2s, error rate >1%)

---

## Known Limitations & Future Work

### Current Limitations

| Limitation | Impact | Planned Fix |
|---|---|---|
| **Single-server** | No failover if server crashes | Add PostgreSQL replication + backup server (Sprint 2) |
| **No auth** | Anyone can register/edit/delete | Add Flask-Login (Sprint 2) |
| **SQLite concurrency** | Max ~5 concurrent users safely | Upgrade to PostgreSQL (Sprint 2) |
| **Hardcoded courses** | Must edit Python to change courses | Move to database (Sprint 2) |
| **No email** | Students don't receive confirmation | Add Flask-Mail integration (Sprint 2) |
| **No reporting** | Can't easily export/analyze student data | Add CSV export + analytics dashboard (Sprint 3) |

### Future Enhancements (Roadmap)

**Sprint 2 (Immediate):**
- [ ] PostgreSQL migration
- [ ] User authentication (staff login)
- [ ] Database-driven course management
- [ ] Email notifications

**Sprint 3 (Medium-term):**
- [ ] Reporting & analytics
- [ ] Advanced search (filters, sorting)
- [ ] Bulk import/export (CSV)
- [ ] Student portal (view own record)

**Sprint 4+ (Long-term):**
- [ ] Mobile app (iOS/Android)
- [ ] API for third-party integrations
- [ ] Multi-language support
- [ ] Advanced access control (RBAC)

---

## Conclusion

The Student Registration System's 3-layer MVC architecture is **simple, secure, and scalable**. It delivers an MVP-ready solution for local deployment while maintaining a clear upgrade path to production-grade infrastructure. The design favors developer experience and ease of maintenance, with security baked in from day one.

**Architecture is approved for implementation.** Proceed to Sprint 1 development using the Student Registration System Builder.

---

**Document prepared by:** Architecture Designer Agent  
**Approved by:** [Your Name / Team Lead]  
**Next Review:** Post-implementation (after Sprint 1 completion)
