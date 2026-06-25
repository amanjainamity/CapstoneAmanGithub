# Architecture — US-002: Administrator Views and Searches Student Records

Version: 1.0 | Date: 2026-06-24

## Current State Analysis

The existing codebase already satisfies most of US-002:

| Requirement | Current Status | Gap |
|-------------|---------------|-----|
| Table with all columns (FR-001) | ✅ students.html has all 8 columns | None |
| Search box + button (FR-002) | ✅ GET ?q= form in students.html | None |
| Button-click trigger (FR-002) | ✅ form submit only | None |
| Empty search → full list (FR-004) | ✅ GET /students with no q= | None |
| No-results message (FR-005) | ✅ "No students match your search." | None |
| View/Edit action (FR-006) | ✅ href to student_detail route | None |
| Delete + confirm() (FR-007) | ✅ confirmDelete() in main.js | None |
| Parameterized SQL (NFR-001) | ✅ ? placeholders throughout | None |
| Search phone + date_of_birth (FR-003) | ❌ database.py queries only 4 columns | **GAP** |

## Gap: Search Column Coverage

`database.py → get_all_students(search)` currently queries:
  first_name, last_name, email, course  ← 4 columns

US-002 FR-003 requires all columns:
  first_name, last_name, email, course, phone, date_of_birth  ← 6 columns

## Architecture Decision

**Scope:** Single function change in the Data Access Layer only.
No new files, no new routes, no template changes required.

**Layer affected:** Data Access Layer (database.py) only.

**Change:** Extend the WHERE clause in get_all_students() from 4 LIKE
conditions to 6 LIKE conditions, adding phone and date_of_birth.

## Component Map

  Presentation Layer      Application Layer      Data Access Layer
  ─────────────────       ─────────────────      ─────────────────
  templates/              app.py                 database.py
  students.html ──────►  GET /students  ──────►  get_all_students(search)
  (no change)             (no change)             ← ONLY CHANGE HERE

## Data Flow (Search Path)

  1. User types term in search box → clicks Search
  2. Browser sends GET /students?q=<term>
  3. app.py reads request.args.get('q', '').strip()
  4. Calls get_all_students(search=term)
  5. database.py executes:
       SELECT * FROM students
       WHERE first_name  LIKE ?
          OR last_name   LIKE ?
          OR email       LIKE ?
          OR course      LIKE ?
          OR phone       LIKE ?       ← NEW
          OR date_of_birth LIKE ?     ← NEW
  6. Rows returned → rendered in students.html table

## SQL Change (parameterized — NFR-001 compliant)

  BEFORE (4 params):
    pattern = f"%{search}%"
    WHERE first_name LIKE ? OR last_name LIKE ?
       OR email LIKE ? OR course LIKE ?
    params = (pattern, pattern, pattern, pattern)

  AFTER (6 params):
    pattern = f"%{search}%"
    WHERE first_name LIKE ? OR last_name LIKE ?
       OR email LIKE ? OR course LIKE ?
       OR phone LIKE ? OR date_of_birth LIKE ?
    params = (pattern, pattern, pattern, pattern, pattern, pattern)

## Files Changed

| File | Change Type | Description |
|------|-------------|-------------|
| database.py | Modified | Extend WHERE clause in get_all_students() to 6 columns |

## Files Not Changed

| File | Reason |
|------|--------|
| app.py | Route handler already passes q= to get_all_students() correctly |
| templates/students.html | Table, search form, messages already satisfy all AC |
| static/main.js | confirmDelete() already satisfies AC-005 |
| config.py | No config changes required |
| tests/test_smoke.py | New test cases added in Stage 5 (Batch B) |

## Security Compliance

- All SQL uses ? parameterized placeholders (NFR-001) ✅
- Jinja2 auto-escaping active in templates (XSS prevention) ✅
- No new input validation gaps introduced ✅
