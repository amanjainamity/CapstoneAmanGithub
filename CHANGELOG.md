# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/),
and this project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- TASK-006: pytest framework for automated test suite (Sprint 1 Batch B)
- TASK-002: Centralized config.py class for configuration management (Sprint 1 Batch B)
- TASK-004: File-based logging to instance/app.log (Sprint 1 Batch B)

### Planned (Sprint 2)
- TASK-010: Flask-Login authentication system
- TASK-011-012: User model and login/logout routes
- TASK-013-014: PostgreSQL migration from SQLite
- TASK-015: Email verification workflow

---

## [0.1.0] - 2026-06-24

### Added
- **TASK-001:** Centralized configuration via `.env` and `config.py`
  - Flask `SECRET_KEY` now persisted across app restarts
  - Environment variables loaded from `.env` file
  - Fallback to sensible defaults if `.env` not found
  
- **TASK-003:** Database backup automation
  - `scripts/backup_db.py` creates timestamped snapshots
  - Backup files stored in `backups/` (git-ignored)
  - Error handling for missing database and invalid paths
  - Validation confirms backup file integrity
  
- **TASK-008:** Dependency vulnerability scanning
  - `pip-audit` for PyPI package scanning
  - `safety` for alternative CVE detection
  - Documentation for running: `pip-audit` or `safety check`
  
- **TASK-009:** Version pinning in `requirements.txt`
  - All dependencies locked to tested versions
  - Reproducible builds across environments
  - Predictable behavior for production deployments

### Changed
- `app.py` (line 15-20): Load `SECRET_KEY` from `config` instead of generating at runtime
- `requirements.txt`: All versions now pinned to exact releases (Flask==3.1.3, Jinja2==3.1.2, etc.)

### Fixed
- **SECRET_KEY Persistence:** Previously lost on app restart; now persisted via `.env` (fixes #1)
- **Database Backup:** No backup strategy existed; now automated via `scripts/backup_db.py` (fixes #2)
- **Dependency Management:** Loose version constraints could break code; now pinned to tested versions (fixes #3)

### Security
- `.env` file properly git-ignored to prevent accidental secret exposure
- Added `pip-audit` and `safety` for continuous vulnerability scanning
- FLASK_SECRET_KEY now managed securely (128+ character random string)
- Parameterized SQL queries remain enforced (no new injection vectors)

### Documentation
- `.env.example` created as configuration template for developers
- CHANGELOG.md created (this file) following Keep a Changelog standard
- TASK descriptions documented in `impl-plan.md` and `impl-code.md`

---

## [0.0.1] - 2026-06-01 (Pre-MVP)

### Added
- Flask 3.1.3 web framework
- SQLite 3.x database with student registration schema
- 3-layer MVC architecture (Presentation → Application → Data Access)
- CRUD operations: register, list, view, edit, delete students
- Jinja2 templating with auto-escaping for XSS prevention
- Parameterized SQL queries preventing SQL injection
- Responsive CSS design (flexbox/grid)
- Client-side form validation (HTML5 + vanilla JavaScript)
- Dual validation (client-side + server-side)
- Email uniqueness constraint at database level

---

## Development Notes

### Sprint 1 (Current) — MVP Stabilization
**Timeline:** Weeks 1-3  
**Focus:** Security, backup, dependency management  
**Status:** In Progress

**Completed:**
- TASK-001: Secrets management ✅
- TASK-003: Database backup ✅
- TASK-008: Dependency scanning ✅
- TASK-009: Version pinning ✅

**In Progress / Blocked:**
- TASK-002: config.py class (depends on TASK-001 ✅)
- TASK-004: Logging (depends on TASK-001, TASK-002)
- TASK-006: Test framework (depends on TASK-001, TASK-009)

### Sprint 2 (Planned) — Security & Scalability
**Timeline:** Weeks 4-7  
**Focus:** Authentication, email verification, PostgreSQL migration  
**Status:** Planning phase

**High Priority:**
- TASK-010: Authentication (Flask-Login)
- TASK-011-012: User model + login routes
- TASK-013-014: PostgreSQL migration

**Medium Priority:**
- TASK-015: Email verification (Flask-Mail + tokens)

---

## Risk Mitigation Log

### HIGH-Priority Risks (Addressed in Sprint 1)

| Risk | Impact | Mitigation | Status |
|------|--------|-----------|--------|
| No secrets management | Credentials hardcoded in code | .env + config.py | ✅ RESOLVED (TASK-001) |
| No database backup | Complete data loss if file deleted | Automated snapshots | ✅ RESOLVED (TASK-003) |
| Unmanaged dependencies | Unexpected code breaks from version updates | pip-audit + safety | ✅ RESOLVED (TASK-008) |
| Version inconsistency | Non-reproducible builds across environments | Pin all versions | ✅ RESOLVED (TASK-009) |

### HIGH-Priority Risks (Deferred to Sprint 2)

| Risk | Impact | Planned Mitigation | Timeline |
|------|--------|-------------------|----------|
| No authentication | Anyone on network can view/edit/delete records | Flask-Login + user model | TASK-010 (Week 4) |
| No email verification | Users can register with emails they don't own | Email tokens + Flask-Mail | TASK-015 (Week 6) |
| SQLite concurrency limit | Max ~5 concurrent users safely | PostgreSQL migration | TASK-013-014 (Week 5) |

---

## Configuration

### Environment Variables (.env)
```bash
FLASK_SECRET_KEY=<128+ char random string>
FLASK_DEBUG=False
DATABASE_PATH=instance/students.db
COURSES=Computer Science,Data Science,Business Administration,Engineering
```

### Running Vulnerability Scans
```bash
# Check for known CVEs in dependencies
pip-audit

# Alternative security scanner
safety check
```

---

## Testing

### Syntax Validation
```bash
python -m py_compile app.py config.py scripts/backup_db.py
```

### Backup Script
```bash
python scripts/backup_db.py
# Output: Backup created at backups/students_backup_YYYYMMDD_HHMMSS.db
```

### Configuration Loading
```bash
python -c "from config import Config; print(Config().SECRET_KEY)"
```

---

## Contributors
- Aman Jain (Requirements, Architecture, Implementation Planning)
- Code Review Peer Agent (Code Review)
- Code Verification Agent (Testing & Validation)

---

## License
[Your License Here]

---

## See Also
- `output/requirements.md` — Functional & non-functional requirements
- `output/architecture.md` — System design & components
- `output/designreview.md` — Risk assessment & findings
- `output/impl-plan.md` — Task breakdown & sprint schedule
- `output/impl-code.md` — Task-level implementation details
- `output/review-code.md` — Peer review findings
- `output/verifycode.md` — Verification & test results

