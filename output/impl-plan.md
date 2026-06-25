# Implementation Plan — Student Registration System

**Date:** 2026-06-23  
**Based On:** designreview.md v1.0  
**Status:** ⏳ DRAFT — Awaiting User Approval  
**Total Tasks:** 32  
**Estimated Duration:** 10-12 weeks to production-ready  
**Critical Path:** 9 weeks (Sprint 1: 3 weeks + Sprint 2: 4 weeks + Sprint 3: 2 weeks)  

---

## Executive Summary

This implementation plan converts the 31 findings from the design review into 32 actionable tasks organized across 3 sprints. The plan prioritizes **4 HIGH-priority security/availability gaps** before production deployment, then addresses **15 MEDIUM-priority items** in Sprint 2 to meet operational requirements, and finally implements **advanced features** in Sprint 3.

**Key Strategic Decisions:**

1. **Sprint 1 (MVP Foundations):** Focus on securing secrets, implementing logging, adding backup, and establishing test coverage. These are force-multipliers that enable safer development in subsequent sprints.

2. **Sprint 2 (Critical Mitigations):** Implement user authentication (Flask-Login), email verification, and PostgreSQL migration. These items are blocking production deployment and must complete before scaling to real users.

3. **Sprint 3 (Production Readiness):** Add advanced compliance features (GDPR, audit logging, data retention), monitoring, and performance optimizations (caching, rate limiting).

**Risk Mitigation Timeline:**
- **End of Sprint 1 (Week 3):** MVP secure from catastrophic data loss (backup implemented)
- **End of Sprint 2 (Week 7):** Production-ready for 50+ concurrent users (auth, email, PostgreSQL complete)
- **End of Sprint 3 (Week 10):** Enterprise-ready with compliance (GDPR, audit, monitoring)

---

## Task Dependency Graph

```
DEPENDENCIES & BLOCKING RELATIONSHIPS:

┌──────────────────────────────────────────────────────────────────────┐
│ SPRINT 1: MVP Foundations (Weeks 1-3)                               │
│                                                                      │
│  Week 1:                                                             │
│  ┌─────────────────────────┐                                         │
│  │ TASK-001: .env & Secrets│────→ [Unblocks all future config]     │
│  └─────────────────────────┘                                         │
│         ↓                                                             │
│  ┌─────────────────────────┐     ┌──────────────────┐               │
│  │ TASK-002: config.py     │────→│ TASK-009: Version│ (parallel)   │
│  └─────────────────────────┘     │ Pinning (1h)     │               │
│                                  └──────────────────┘               │
│  Week 2:                                                             │
│  ┌─────────────────────────┐                                         │
│  │ TASK-003: Backup Script │────→ [Protects data]                  │
│  └─────────────────────────┘                                         │
│         ↓                                                             │
│  ┌─────────────────────────┐                                         │
│  │ TASK-004: Error Logging │────→ [Enables debugging]               │
│  └─────────────────────────┘                                         │
│                                                                      │
│  ┌──────────────────────────────────┐                               │
│  │ TASK-005: Runbook & Troubleshoot │ [Operational ref]            │
│  └──────────────────────────────────┘                               │
│                                                                      │
│  Week 3:                                                             │
│  ┌─────────────────────────┐                                         │
│  │ TASK-006: Test Framework│────→ [Sprint 1 & 2 enabler]           │
│  └─────────────────────────┘                                         │
│         ↓                                                             │
│  ┌─────────────────────────┐     ┌──────────────────┐               │
│  │ TASK-007: Unit Tests    │────→│ TASK-008: Dep.   │ (parallel)   │
│  │                         │     │ Security Scan    │               │
│  └─────────────────────────┘     └──────────────────┘               │
│                                                                      │
│ ✅ Sprint 1 Complete: System secure from data loss; tests passing   │
└──────────────────────────────────────────────────────────────────────┘
         ↓↓↓ SPRINT 1 COMPLETE — UNBLOCKS SPRINT 2 ↓↓↓

┌──────────────────────────────────────────────────────────────────────┐
│ SPRINT 2: Critical Mitigations (Weeks 4-7)                           │
│                                                                      │
│  Week 4 (Start of Sprint 2):                                         │
│  ┌─────────────────────────────────┐                                 │
│  │ TASK-010: Auth Design & Planning│────→ Unblocks TASK-011, 012   │
│  │ (includes Flask-Login selection)│                                │
│  └─────────────────────────────────┘                                 │
│         ↓                                                             │
│  ┌───────────────────────────────────────┐                           │
│  │ TASK-011: Create Users Table & Schema│────→ Unblocks TASK-012   │
│  └───────────────────────────────────────┘                           │
│         ↓                                                             │
│  ┌──────────────────────────────────┐                                │
│  │ TASK-012: Implement Login/Logout │────→ Unblocks TASK-015       │
│  │ (Flask-Login + routes)           │                                │
│  └──────────────────────────────────┘                                │
│                                                                      │
│  Parallel Track:                                                     │
│  ┌──────────────────────────────────────────┐                        │
│  │ TASK-013: PostgreSQL Prep & Design      │────→ Unblocks TASK-014 │
│  │ (schema migration, dependencies)        │                         │
│  └──────────────────────────────────────────┘                        │
│         ↓                                                             │
│  ┌────────────────────────────────────────────┐                      │
│  │ TASK-014: Execute PostgreSQL Migration    │────→ Unblocks TASK-016│
│  │ (data migration, testing, rollback plan)  │                      │
│  └────────────────────────────────────────────┘                      │
│         ↓                                                             │
│  ┌────────────────────────────────────────┐                          │
│  │ TASK-016: PostgreSQL Testing & Tuning  │ [Post-migration]         │
│  └────────────────────────────────────────┘                          │
│                                                                      │
│  Week 5-6:                                                           │
│  ┌──────────────────────────────────────┐                            │
│  │ TASK-015: Email Verification Workflow│────→ Requires TASK-012    │
│  │ (Flask-Mail, verification token)     │     (login infrastructure)│
│  └──────────────────────────────────────┘                            │
│                                                                      │
│  ┌────────────────────────────────────────┐                          │
│  │ TASK-017: Database Indexing           │ [Performance optimization]│
│  └────────────────────────────────────────┘                          │
│                                                                      │
│  ┌────────────────────────────────────────┐                          │
│  │ TASK-018: Data Validation Enhancements│ [Data quality]           │
│  └────────────────────────────────────────┘                          │
│                                                                      │
│  Week 7:                                                             │
│  ┌─────────────────────────────┐                                     │
│  │ TASK-019: Audit Logging     │ [Compliance/security]              │
│  └─────────────────────────────┘                                     │
│                                                                      │
│  ┌──────────────────────────────────┐                                │
│  │ TASK-020: Monitoring & Observab. │ [Operational visibility]      │
│  └──────────────────────────────────┘                                │
│                                                                      │
│ ✅ Sprint 2 Complete: Production-ready for 50+ concurrent users     │
└──────────────────────────────────────────────────────────────────────┘
         ↓↓↓ SPRINT 2 COMPLETE — PRODUCTION DEPLOYMENT ↓↓↓

┌──────────────────────────────────────────────────────────────────────┐
│ SPRINT 3: Advanced Features & Compliance (Weeks 8-10)                │
│                                                                      │
│  Week 8:                                                             │
│  ┌──────────────────────────────────────┐                            │
│  │ TASK-021: GDPR Compliance Assessment │────→ Unblocks TASK-022, 023│
│  │ (determine applicability)            │                            │
│  └──────────────────────────────────────┘                            │
│         ↓                                                             │
│  ┌────────────────────────────────────────┐                          │
│  │ TASK-022: Implement Right to be        │ [Delete/export endpoints]│
│  │           Forgotten & Data Portability │                          │
│  └────────────────────────────────────────┘                          │
│                                                                      │
│  ┌───────────────────────────────────────┐                           │
│  │ TASK-023: Data Retention Policy Impl. │ [Automated cleanup]      │
│  └───────────────────────────────────────┘                           │
│                                                                      │
│  Week 9:                                                             │
│  ┌────────────────────────────────────────┐                          │
│  │ TASK-024: Graceful Degradation        │ [Failure handling]        │
│  └────────────────────────────────────────┘                          │
│                                                                      │
│  ┌────────────────────────────────────────┐                          │
│  │ TASK-025: Uptime SLA Definition       │ [Service level agreement]│
│  └────────────────────────────────────────┘                          │
│                                                                      │
│  ┌────────────────────────────────────────┐                          │
│  │ TASK-026: Rate Limiting & CAPTCHA     │ [DoS protection]         │
│  └────────────────────────────────────────┘                          │
│                                                                      │
│  Week 10:                                                            │
│  ┌────────────────────────────────────────┐                          │
│  │ TASK-027: Caching Strategy (Redis)    │ [Performance]            │
│  └────────────────────────────────────────┘                          │
│                                                                      │
│  ┌────────────────────────────────────────┐                          │
│  │ TASK-028: Advanced Monitoring/Alerting│ [Ops visibility]         │
│  └────────────────────────────────────────┘                          │
│                                                                      │
│ ✅ Sprint 3 Complete: Enterprise-ready with compliance & monitoring  │
└──────────────────────────────────────────────────────────────────────┘

CRITICAL PATH ANALYSIS:
  Path 1 (Auth): TASK-010 → TASK-011 → TASK-012 → TASK-015 = 40 hours (5 days)
  Path 2 (PostgreSQL): TASK-013 → TASK-014 → TASK-016 = 36 hours (4.5 days)
  Parallel: Both paths can run simultaneously in Sprint 2 ✅

  Total Critical Path: Max(40h, 36h) = 40 hours
  → Sprint 2 is 4 weeks; plenty of buffer
```

---

## Sprint 1: MVP Foundations (Weeks 1-3)

### Sprint 1 Goals

- ✅ Secure secrets management (prevent session invalidation on restart)
- ✅ Implement backup strategy (prevent data loss from file corruption)
- ✅ Add logging to file (enable post-mortem debugging)
- ✅ Establish test framework (80%+ code coverage)
- ✅ Pin dependencies (prevent version conflicts)

### Sprint 1 Tasks

| Task ID | Title | Effort | Priority | Dependencies | Owner | Status | Risk |
|---------|-------|--------|----------|--------------|-------|--------|------|
| TASK-001 | .env File & Secrets Management | 2h | 🔴 HIGH | None | TBD | ⏳ Ready | LOW |
| TASK-002 | Create config.py (Configuration) | 4h | 🔴 HIGH | TASK-001 | TBD | 🚫 Blocked | LOW |
| TASK-003 | Backup Script Implementation | 4h | 🔴 HIGH | None | TBD | ⏳ Ready | LOW |
| TASK-004 | Error Logging to File | 4h | 🟡 MEDIUM | TASK-001 | TBD | 🚫 Blocked | LOW |
| TASK-005 | Runbook & Troubleshooting Guide | 3h | 🟡 MEDIUM | TASK-003, TASK-004 | TBD | 🚫 Blocked | LOW |
| TASK-006 | Test Framework Setup (pytest) | 8h | 🟡 MEDIUM | TASK-001 | TBD | 🚫 Blocked | MEDIUM |
| TASK-007 | Unit Tests Implementation | 6h | 🟡 MEDIUM | TASK-006 | TBD | 🚫 Blocked | MEDIUM |
| TASK-008 | Dependency Security Scanning | 2h | 🟡 MEDIUM | None | TBD | ⏳ Ready | LOW |
| TASK-009 | Version Pinning (requirements.txt) | 1h | 🟡 MEDIUM | None | TBD | ⏳ Ready | LOW |

**Sprint 1 Summary:**
- **Total Tasks:** 9
- **Total Effort:** 34 hours (4.25 person-days)
- **Ready to Start:** 4 tasks (TASK-001, 003, 008, 009)
- **Blocked at Start:** 5 tasks
- **Parallel Tracks:** 
  - Track A: Secrets (TASK-001 → TASK-002 → TASK-004)
  - Track B: Backup (TASK-003 → TASK-005)
  - Track C: Testing (TASK-006 → TASK-007)
  - Track D: Dependencies (TASK-008, TASK-009)

---

## Sprint 2: Critical Mitigations (Weeks 4-7)

### Sprint 2 Goals

- ✅ Implement user authentication (Flask-Login)
- ✅ Implement email verification workflow
- ✅ Migrate to PostgreSQL (remove concurrency limits)
- ✅ Add audit logging (compliance requirement)
- ✅ Establish monitoring & observability

### Sprint 2 Tasks

| Task ID | Title | Effort | Priority | Dependencies | Owner | Status | Risk |
|---------|-------|--------|----------|--------------|-------|--------|------|
| TASK-010 | Authentication Architecture Design | 4h | 🔴 HIGH | None | TBD | ⏳ Ready | MEDIUM |
| TASK-011 | Create Users Table & User Model | 4h | 🔴 HIGH | TASK-010 | TBD | 🚫 Blocked | MEDIUM |
| TASK-012 | Login/Logout Routes (Flask-Login) | 8h | 🔴 HIGH | TASK-011 | TBD | 🚫 Blocked | MEDIUM |
| TASK-013 | PostgreSQL Migration Planning | 6h | 🔴 HIGH | None | TBD | ⏳ Ready | HIGH |
| TASK-014 | Execute PostgreSQL Migration | 20h | 🔴 HIGH | TASK-013 | TBD | 🚫 Blocked | HIGH |
| TASK-015 | Email Verification Workflow | 12h | 🔴 HIGH | TASK-012 | TBD | 🚫 Blocked | HIGH |
| TASK-016 | PostgreSQL Testing & Tuning | 8h | 🟡 MEDIUM | TASK-014 | TBD | 🚫 Blocked | MEDIUM |
| TASK-017 | Database Indexing Implementation | 4h | 🟡 MEDIUM | TASK-014 | TBD | 🚫 Blocked | LOW |
| TASK-018 | Data Validation Rules Enhancement | 8h | 🟡 MEDIUM | None | TBD | ⏳ Ready | LOW |
| TASK-019 | Audit Logging Implementation | 12h | 🟡 MEDIUM | TASK-014 | TBD | 🚫 Blocked | MEDIUM |
| TASK-020 | Monitoring & Observability Setup | 12h | 🟡 MEDIUM | TASK-004 | TBD | 🚫 Blocked | MEDIUM |

**Sprint 2 Summary:**
- **Total Tasks:** 11
- **Total Effort:** 98 hours (12.25 person-days)
- **Ready to Start:** 4 tasks (TASK-010, 013, 018)
- **Blocked at Start:** 8 tasks
- **Critical Path:** TASK-010 → 011 → 012 → 015 (28 hours = 3.5 days)
- **Parallel Tracks:**
  - Track A: Authentication (TASK-010 → 011 → 012 → 015)
  - Track B: PostgreSQL (TASK-013 → 014 → 016, 017, 019)
  - Track C: Data quality (TASK-018, 020)

**Constraint:** PostgreSQL migration (TASK-014) is resource-intensive; recommend 1-2 developers full-time.

---

## Sprint 3: Advanced Features & Compliance (Weeks 8-10)

### Sprint 3 Goals

- ✅ Implement GDPR compliance features
- ✅ Add data retention policy automation
- ✅ Implement rate limiting & bot protection
- ✅ Add caching layer for performance
- ✅ Advanced monitoring & alerting

### Sprint 3 Tasks

| Task ID | Title | Effort | Priority | Dependencies | Owner | Status | Risk |
|---------|-------|--------|----------|--------------|-------|--------|------|
| TASK-021 | GDPR Compliance Assessment | 4h | 🟡 MEDIUM | None | TBD | ⏳ Ready | MEDIUM |
| TASK-022 | Right to Forgotten & Data Portability | 12h | 🟡 MEDIUM | TASK-021 | TBD | 🚫 Blocked | MEDIUM |
| TASK-023 | Data Retention Policy Automation | 8h | 🟡 MEDIUM | TASK-021 | TBD | 🚫 Blocked | LOW |
| TASK-024 | Graceful Degradation (Health Checks) | 4h | 🟡 MEDIUM | TASK-020 | TBD | 🚫 Blocked | LOW |
| TASK-025 | Uptime SLA Definition & Monitoring | 2h | 🟡 MEDIUM | TASK-021 | TBD | 🚫 Blocked | LOW |
| TASK-026 | Rate Limiting & CAPTCHA | 12h | 🟡 MEDIUM | TASK-012 | TBD | 🚫 Blocked | MEDIUM |
| TASK-027 | Caching Strategy (Redis) | 16h | 🟡 MEDIUM | TASK-016 | TBD | 🚫 Blocked | MEDIUM |
| TASK-028 | Advanced Monitoring/Alerting (Sentry) | 8h | 🟡 MEDIUM | TASK-020 | TBD | 🚫 Blocked | LOW |

**Sprint 3 Summary:**
- **Total Tasks:** 8
- **Total Effort:** 66 hours (8.25 person-days)
- **Ready to Start:** 2 tasks (TASK-021)
- **Blocked at Start:** 7 tasks (all depend on Sprint 2 completion)
- **Parallel Tracks:**
  - Track A: GDPR (TASK-021 → 022, 023, 025)
  - Track B: Performance (TASK-027)
  - Track C: Operations (TASK-024, 028, 026)

---

## Detailed Task Cards

### TASK-001: .env File & Secrets Management

**Risk Addressed:** Security 1.5 (Secrets Management)  
**Priority:** 🔴 **HIGH**  
**Effort:** 2h  
**Dependencies:** None  
**Blocked By:** None  
**Owner:** TBD  

**Description:**

Currently, `FLASK_SECRET_KEY` is randomly generated on each app restart if not set in environment, causing session invalidation. Implement a `.env` file to persist secrets across restarts and enable environment-specific configuration.

**Acceptance Criteria:**

- [ ] Create `.env` file in project root with `FLASK_SECRET_KEY` set to a fixed value (32+ characters)
- [ ] Create `.env.example` template for developers
- [ ] Update `.gitignore` to exclude `.env` file from version control
- [ ] Add `python-dotenv` to `requirements.txt`
- [ ] Update `app.py` to load from `.env` using `load_dotenv()`
- [ ] Verify app.secret_key persists across restarts
- [ ] Document .env setup in README.md

**Implementation Notes:**

```python
# app.py
from dotenv import load_dotenv
import os

load_dotenv()  # Load from .env file

app.secret_key = os.environ.get("FLASK_SECRET_KEY")
if not app.secret_key:
    raise ValueError("FLASK_SECRET_KEY not set in .env file")
```

```ini
# .env.example
FLASK_SECRET_KEY=your-secret-key-here-minimum-32-characters
FLASK_DEBUG=False
FLASK_ENV=development
DATABASE_URL=sqlite:///instance/students.db
```

**Definition of Done:**

- [ ] Code implemented and committed
- [ ] `.env` created with valid secret key
- [ ] `.gitignore` updated
- [ ] Manual testing: Restart app 3 times, verify sessions persist
- [ ] README.md updated with setup instructions

---

### TASK-002: Create config.py (Configuration Management)

**Risk Addressed:** Operability 6.2 (Configuration Management)  
**Priority:** 🔴 **HIGH**  
**Effort:** 4h  
**Dependencies:** TASK-001 (.env foundation)  
**Blocked By:** TASK-001  
**Owner:** TBD  

**Description:**

Centralize application configuration (hardcoded values, environment-specific settings) into a `config.py` module. Move COURSES list, database path, pagination settings, and environment-specific configs into config classes.

**Acceptance Criteria:**

- [ ] Create `config.py` with base Config class
- [ ] Implement DevelopmentConfig and ProductionConfig subclasses
- [ ] Move COURSES list from app.py to config
- [ ] Move DATABASE_PATH from database.py to config
- [ ] Move ITEMS_PER_PAGE and other constants to config
- [ ] Update app.py to load config from environment
- [ ] Update database.py to read DATABASE_PATH from config
- [ ] No hardcoded values remain in app.py or database.py
- [ ] Verify app runs with both development and production configs

**Implementation Notes:**

```python
# config.py
import os

class Config:
    DEBUG = False
    DATABASE_PATH = os.path.join(os.path.dirname(__file__), "instance", "students.db")
    ITEMS_PER_PAGE = 20
    COURSES = [
        "Computer Science",
        "Information Technology",
        "Data Science",
        "Cybersecurity",
        "Software Engineering"
    ]

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False

def get_config():
    env = os.environ.get("FLASK_ENV", "development")
    config_map = {
        "development": DevelopmentConfig,
        "production": ProductionConfig
    }
    return config_map.get(env, DevelopmentConfig)()
```

**Definition of Done:**

- [ ] Code implemented and tested
- [ ] config.py added to repository
- [ ] app.py refactored to use config
- [ ] database.py refactored to use config
- [ ] App starts with FLASK_ENV=development and FLASK_ENV=production
- [ ] All tests pass
- [ ] Code reviewed

---

### TASK-003: Backup Script Implementation

**Risk Addressed:** Availability 4.1 (Backup Strategy)  
**Priority:** 🔴 **HIGH**  
**Effort:** 4h  
**Dependencies:** None  
**Blocked By:** None  
**Owner:** TBD  

**Description:**

Implement daily backup script to prevent catastrophic data loss from file corruption, accidental deletion, or disk failure. Script will copy SQLite database to timestamped backup files and retain only the last 7 days of backups.

**Acceptance Criteria:**

- [ ] Create `backup_db.sh` script in project root
- [ ] Script copies `instance/students.db` to `backups/students_YYYYMMDD_HHMMSS.db`
- [ ] Script automatically deletes backups older than 7 days
- [ ] Backups/ directory created and added to .gitignore
- [ ] Script is executable (chmod +x backup_db.sh)
- [ ] Manual test: Run backup script, verify backup file created
- [ ] Manual test: Verify backups older than 7 days deleted
- [ ] Document backup/restore procedure in RUNBOOK.md
- [ ] Create cron job template for automated daily backups

**Implementation Notes:**

```bash
#!/bin/bash
# backup_db.sh

BACKUP_DIR="backups"
DB_FILE="instance/students.db"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

# Create backup directory if not exists
mkdir -p $BACKUP_DIR

# Check if database file exists
if [ ! -f "$DB_FILE" ]; then
    echo "Error: Database file not found at $DB_FILE"
    exit 1
fi

# Create backup
cp "$DB_FILE" "$BACKUP_DIR/students_$TIMESTAMP.db"
echo "Backup created: $BACKUP_DIR/students_$TIMESTAMP.db"

# Delete backups older than 7 days
find $BACKUP_DIR -name "students_*.db" -mtime +7 -delete
echo "Old backups removed (older than 7 days)"
```

Cron setup:
```bash
# Run daily at 2 AM
0 2 * * * cd /path/to/project && ./backup_db.sh
```

**Definition of Done:**

- [ ] Script created and tested
- [ ] backups/ directory excluded from version control
- [ ] Manual backup/restore tested
- [ ] Cron job configured (or instructions documented)
- [ ] RUNBOOK.md updated with backup/restore procedures

---

### TASK-004: Error Logging to File

**Risk Addressed:** Maintainability 5.4 (Error Logging)  
**Priority:** 🟡 **MEDIUM**  
**Effort:** 4h  
**Dependencies:** TASK-001 (.env for config)  
**Blocked By:** TASK-001  
**Owner:** TBD  

**Description:**

Add file-based logging to enable post-mortem debugging of production issues. Configure logging to write to `instance/app.log` with timestamp, level (INFO, WARNING, ERROR), and message.

**Acceptance Criteria:**

- [ ] Configure Python logging module with FileHandler and StreamHandler
- [ ] Logs written to `instance/app.log` in text format
- [ ] Log format includes timestamp, log level, module name, and message
- [ ] instance/app.log added to .gitignore
- [ ] All major functions log relevant events (registration, errors, etc.)
- [ ] Log level set to INFO (not DEBUG for production)
- [ ] Test: Trigger error, verify logged to file
- [ ] Test: Verify logs persist across app restarts
- [ ] No sensitive data (passwords, emails) logged

**Implementation Notes:**

```python
# app.py
import logging
import os

# Configure logging
log_file = os.path.join(os.path.dirname(__file__), "instance", "app.log")
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

@app.route("/register", methods=["POST"])
def register():
    logger.info(f"Registration attempt initiated")
    try:
        email = request.form.get("email")
        create_student(...)
        logger.info(f"Student registered successfully: {email}")
        # ...
    except Exception as e:
        logger.error(f"Registration failed: {str(e)}")
        flash("Registration error", "danger")
```

**Definition of Done:**

- [ ] Logging configured in app.py
- [ ] instance/app.log added to .gitignore
- [ ] Logger used in key functions (register, login, etc.)
- [ ] Manual testing: Verify logs written to file
- [ ] Tests pass with logging enabled
- [ ] Code reviewed

---

### TASK-005: Runbook & Troubleshooting Guide

**Risk Addressed:** Operability 6.4 (Runbooks & Documentation)  
**Priority:** 🟡 **MEDIUM**  
**Effort:** 3h  
**Dependencies:** TASK-003 (Backup), TASK-004 (Logging)  
**Blocked By:** TASK-003, TASK-004  
**Owner:** TBD  

**Description:**

Create comprehensive operational runbook documenting common issues, troubleshooting procedures, backup/restore steps, and database query examples for support staff and developers.

**Acceptance Criteria:**

- [ ] Create `RUNBOOK.md` in project root
- [ ] Document 5+ common issues with symptoms, root causes, and resolutions
- [ ] Include backup/restore procedures with step-by-step instructions
- [ ] Include emergency database access procedures (sqlite3 CLI)
- [ ] Include CSV export procedure for data migration
- [ ] Include health check procedures
- [ ] Format using Markdown with clear headings and code blocks
- [ ] Proofread for clarity and accuracy

**Sample Section:**

```markdown
# Operations Runbook

## Common Issues & Troubleshooting

### Issue: "database is locked" Error
**Symptoms:** User sees 500 error, logs show "database is locked"
**Root Cause:** SQLite write lock from concurrent request
**Resolution:**
1. Stop Flask app: Ctrl+C
2. Check for stalled processes: ps aux | grep python
3. Kill if necessary: kill -9 [PID]
4. Restart app: python app.py

## Backup & Recovery
### Manual Backup
cp instance/students.db backups/students_$(date +%Y%m%d_%H%M%S).db

### Restore from Backup
1. Stop app: Ctrl+C
2. Restore: cp backups/students_YYYYMMDD_HHMMSS.db instance/students.db
3. Start app: python app.py
4. Verify in web interface
```

**Definition of Done:**

- [ ] RUNBOOK.md created with comprehensive content
- [ ] At least 5 common issues documented
- [ ] Backup/restore procedures included
- [ ] Database access procedures included
- [ ] Code examples tested
- [ ] Proofread and validated

---

### TASK-006: Test Framework Setup (pytest)

**Risk Addressed:** Maintainability 5.2 (Test Coverage)  
**Priority:** 🟡 **MEDIUM**  
**Effort:** 8h  
**Dependencies:** TASK-001 (.env setup)  
**Blocked By:** TASK-001  
**Owner:** TBD  

**Description:**

Set up pytest testing framework with fixtures, configuration, and test structure. Establish baseline for 80%+ code coverage target. Create conftest.py with database fixtures and Flask app fixtures.

**Acceptance Criteria:**

- [ ] Add pytest, pytest-flask, pytest-cov to requirements.txt
- [ ] Create tests/ directory structure
- [ ] Create conftest.py with:
  - [ ] Temporary SQLite database fixture
  - [ ] Flask app test client fixture
  - [ ] Sample database fixtures
- [ ] Create test configuration (pytest.ini or setup.cfg)
- [ ] Implement at least 15 unit tests covering database functions
- [ ] Implement at least 5 integration tests covering routes
- [ ] Run pytest and verify all tests pass
- [ ] Generate coverage report: pytest --cov=. --cov-report=html
- [ ] Verify 80%+ code coverage achieved

**Test Structure:**

```
tests/
├─ conftest.py (shared fixtures)
├─ test_database.py (CRUD operations)
├─ test_routes.py (Flask routes)
└─ test_validation.py (form validation)
```

**Sample Test:**

```python
# tests/test_database.py
import pytest
from database import create_student, get_student_by_id

def test_create_student_valid(setup_db):
    """Unit test: Create student with valid data."""
    create_student("John", "Doe", "john@example.com", None, "CS", "2000-01-01", None)
    student = get_student_by_id(1)
    assert student["email"] == "john@example.com"
    assert student["first_name"] == "John"

def test_create_student_duplicate_email(setup_db):
    """Unit test: Duplicate email raises exception."""
    create_student("John", "Doe", "john@example.com", None, "CS", "2000-01-01", None)
    with pytest.raises(Exception, match="UNIQUE constraint failed"):
        create_student("Jane", "Smith", "john@example.com", None, "IT", "2000-01-01", None)
```

**Definition of Done:**

- [ ] pytest and dependencies installed
- [ ] tests/ directory created with conftest.py
- [ ] 20+ tests implemented with 80%+ coverage
- [ ] All tests pass: pytest -v
- [ ] Coverage report generated: pytest --cov=. --cov-report=term
- [ ] Code reviewed

---

### TASK-007: Unit Tests Implementation

**Risk Addressed:** Maintainability 5.2 (Test Coverage)  
**Priority:** 🟡 **MEDIUM**  
**Effort:** 6h  
**Dependencies:** TASK-006 (Test Framework)  
**Blocked By:** TASK-006  
**Owner:** TBD  

**Description:**

Implement comprehensive unit and integration tests for database CRUD operations, Flask routes, and form validation. Target 80%+ code coverage with focus on critical paths (registration, student listing, error handling).

**Acceptance Criteria:**

- [ ] Create test_database.py with tests for:
  - [ ] create_student() - valid data, duplicate email, missing fields
  - [ ] get_student_by_id() - valid ID, invalid ID
  - [ ] get_all_students() - empty table, populated table
  - [ ] update_student() - valid update, invalid ID
  - [ ] delete_student() - valid delete, invalid ID
- [ ] Create test_routes.py with tests for:
  - [ ] GET / (index page)
  - [ ] POST /register (valid, duplicate email, missing field)
  - [ ] GET /students (list all)
  - [ ] POST /students/search (search functionality)
  - [ ] GET /students/<id> (view detail)
  - [ ] POST /students/<id>/edit (update)
  - [ ] POST /students/<id>/delete (delete)
  - [ ] 404 handler
- [ ] Create test_validation.py with tests for validation helper
- [ ] Achieve 80%+ code coverage
- [ ] All tests pass: pytest -v
- [ ] Generate and review coverage report

**Definition of Done:**

- [ ] All test files created and implemented
- [ ] pytest runs with 0 failures: pytest -v
- [ ] Coverage >= 80%: pytest --cov=. --cov-report=term
- [ ] Coverage report reviewed for gaps
- [ ] All critical paths covered
- [ ] Tests documented with docstrings

---

### TASK-008: Dependency Security Scanning

**Risk Addressed:** Integration 8.3 (Dependency Security)  
**Priority:** 🟡 **MEDIUM**  
**Effort:** 2h  
**Dependencies:** None  
**Blocked By:** None  
**Owner:** TBD  

**Description:**

Implement automated security scanning for known vulnerabilities in Python dependencies. Set up `safety` tool to check requirements.txt against CVE database.

**Acceptance Criteria:**

- [ ] Install safety: pip install safety
- [ ] Run initial scan: safety check -r requirements.txt
- [ ] Document any found vulnerabilities
- [ ] Create security scanning script: scripts/security_scan.sh
- [ ] Script runs safety check and outputs results
- [ ] Document remediation steps for any found CVEs
- [ ] Add to pre-commit hook (optional)

**Implementation Notes:**

```bash
#!/bin/bash
# scripts/security_scan.sh

echo "Running dependency security scan..."
safety check -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ No known vulnerabilities found"
else
    echo "❌ Vulnerabilities found! Review output above."
    exit 1
fi
```

**Definition of Done:**

- [ ] safety installed
- [ ] Initial scan completed and documented
- [ ] Scan script created and tested
- [ ] No critical vulnerabilities present (or remediation plan documented)
- [ ] Documentation updated

---

### TASK-009: Version Pinning (requirements.txt)

**Risk Addressed:** Integration 8.2 (Version Pinning)  
**Priority:** 🟡 **MEDIUM**  
**Effort:** 1h  
**Dependencies:** None  
**Blocked By:** None  
**Owner:** TBD  

**Description:**

Pin Flask and other dependencies to specific versions to prevent breaking changes from automatic upgrades. Replace loose versioning (>=) with exact versions (==).

**Acceptance Criteria:**

- [ ] Update Flask version from >=3.0.0 to ==3.1.3 (current tested version)
- [ ] Pin python-dotenv to ==1.0.0
- [ ] Pin pytest to ==7.4.0
- [ ] Pin pytest-flask to ==1.2.0
- [ ] Pin pytest-cov to ==4.1.0
- [ ] All other dependencies pinned to exact versions
- [ ] Test that app runs with pinned versions: python app.py
- [ ] Test that tests pass with pinned versions: pytest

**Example:**

```
# requirements.txt (before)
Flask>=3.0.0
python-dotenv>=1.0.0
pytest>=7.0.0

# requirements.txt (after)
Flask==3.1.3
python-dotenv==1.0.0
pytest==7.4.0
pytest-flask==1.2.0
pytest-cov==4.1.0
```

**Definition of Done:**

- [ ] requirements.txt updated with pinned versions
- [ ] App runs: python app.py
- [ ] Tests pass: pytest -v
- [ ] Committed to repository

---

### TASK-010: Authentication Architecture Design

**Risk Addressed:** Security 1.4 (Authentication & Authorization Gap)  
**Priority:** 🔴 **HIGH**  
**Effort:** 4h  
**Dependencies:** None  
**Blocked By:** None  
**Owner:** TBD  

**Description:**

Design authentication and authorization architecture including user roles (ADMIN, STAFF, STUDENT, PUBLIC), login flow, session management, and RBAC implementation. Select Flask-Login as framework and plan database schema.

**Acceptance Criteria:**

- [ ] Document authentication design in architecture.md
- [ ] Define user roles and permissions:
  - [ ] ADMIN: Full access to all records
  - [ ] STAFF: Can view, create, edit records; cannot delete
  - [ ] STUDENT: Can view own record only
  - [ ] PUBLIC: Can access registration form only
- [ ] Plan user database schema (id, username, email, password_hash, role, created_at)
- [ ] Plan login flow (GET /login, POST /login, GET /logout)
- [ ] Plan role-based access control implementation
- [ ] Select Flask-Login as authentication framework
- [ ] Plan session configuration
- [ ] Document in design document

**Design Output:**

```
Authentication Architecture:

User Table Schema:
- id (INTEGER PRIMARY KEY)
- username (TEXT UNIQUE NOT NULL)
- email (TEXT UNIQUE NOT NULL)
- password_hash (TEXT NOT NULL)  [bcrypt hash]
- role (TEXT NOT NULL)  [ADMIN, STAFF, STUDENT]
- created_at (DATETIME)

Routes:
- GET /login → Show login form
- POST /login → Authenticate user, create session
- GET /logout → Destroy session
- GET /register → Show registration form (PUBLIC)
- POST /register → Create student (PUBLIC)

RBAC Rules:
- @login_required on /students, /admin
- @admin_required on /admin
- Student can only view their own record
- STAFF cannot delete records
```

**Definition of Done:**

- [ ] Design document created/updated in architecture.md
- [ ] User schema finalized and documented
- [ ] Login flow documented
- [ ] RBAC rules documented
- [ ] Flask-Login selected and libraries documented
- [ ] Design reviewed with team

---

### TASK-011: Create Users Table & User Model

**Risk Addressed:** Security 1.4 (Authentication & Authorization Gap)  
**Priority:** 🔴 **HIGH**  
**Effort:** 4h  
**Dependencies:** TASK-010 (Design)  
**Blocked By:** TASK-010  
**Owner:** TBD  

**Description:**

Implement users table in SQLite with password hashing using Werkzeug. Create User model class with methods for password hashing and verification. Add Flask-Login integration.

**Acceptance Criteria:**

- [ ] Add Werkzeug to requirements.txt (already included with Flask)
- [ ] Create users table with schema from TASK-010
- [ ] Implement User class in database.py with:
  - [ ] set_password(password) - hash and store
  - [ ] check_password(password) - verify hash
  - [ ] get_user_by_username(username)
  - [ ] get_user_by_id(id)
  - [ ] create_user(username, email, password, role)
- [ ] Implement Flask-Login UserMixin integration
- [ ] Add @login_manager.user_loader callback
- [ ] Create migration script or init_db update to create users table
- [ ] Add test data: admin user (admin/admin123)
- [ ] Verify password hashing works: test hash, verify, wrong password
- [ ] All tests pass

**Implementation Notes:**

```python
# database.py
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin

class User(UserMixin):
    def __init__(self, id, username, email, role):
        self.id = id
        self.username = username
        self.email = email
        self.role = role
    
    def set_password(self, password):
        """Hash and store password."""
        return generate_password_hash(password)
    
    def check_password(self, password, password_hash):
        """Verify password against hash."""
        return check_password_hash(password_hash, password)

def create_user(username, email, password, role='STAFF'):
    """Create new user with hashed password."""
    user = User(None, username, email, role)
    password_hash = user.set_password(password)
    
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO users (username, email, password_hash, role) VALUES (?, ?, ?, ?)",
            (username, email, password_hash, role)
        )
        conn.commit()

# app.py
from flask_login import LoginManager, UserMixin
from database import User, get_user_by_id

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    user_data = get_user_by_id(user_id)
    if user_data:
        return User(user_data['id'], user_data['username'], user_data['email'], user_data['role'])
    return None
```

**Definition of Done:**

- [ ] users table created
- [ ] User class implemented with password hashing
- [ ] Flask-Login integration complete
- [ ] Test user created (admin/admin123)
- [ ] Password hashing tested
- [ ] All tests pass
- [ ] Code reviewed

---

### TASK-012: Login/Logout Routes (Flask-Login)

**Risk Addressed:** Security 1.4 (Authentication & Authorization Gap)  
**Priority:** 🔴 **HIGH**  
**Effort:** 8h  
**Dependencies:** TASK-011 (User Model)  
**Blocked By:** TASK-011  
**Owner:** TBD  

**Description:**

Implement login and logout routes with Flask-Login. Create login form, authenticate user, manage sessions, and protect routes with @login_required decorator. Add role-based access control to key routes.

**Acceptance Criteria:**

- [ ] Create login.html template with login form (username, password)
- [ ] Implement GET /login → Show login form
- [ ] Implement POST /login → Authenticate, create session, redirect to /students
- [ ] Implement GET /logout → Destroy session, redirect to /
- [ ] Add @login_required to /students route
- [ ] Add @login_required to student detail/edit/delete routes
- [ ] Add role check for admin routes (future)
- [ ] Flash messages for login success/failure
- [ ] Login form validation (username/password required)
- [ ] Redirect to /login for unauthorized access
- [ ] Test: Login with valid credentials → success
- [ ] Test: Login with invalid credentials → flash error
- [ ] Test: Logout → session destroyed
- [ ] Test: Access /students without login → redirect to /login

**Templates:**

```html
<!-- templates/login.html -->
<form method="POST" action="/login">
    <input type="text" name="username" placeholder="Username" required>
    <input type="password" name="password" placeholder="Password" required>
    <button type="submit">Login</button>
</form>
```

**Routes:**

```python
# app.py
from flask_login import login_user, logout_user, login_required, current_user

@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("students"))
    
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        
        user_data = get_user_by_username(username)
        if user_data and verify_password(password, user_data['password_hash']):
            user = User(user_data['id'], user_data['username'], user_data['email'], user_data['role'])
            login_user(user)
            flash(f"Welcome, {username}!", "success")
            return redirect(url_for("students"))
        else:
            flash("Invalid username or password", "danger")
    
    return render_template("login.html")

@app.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("index"))

@app.route("/students")
@login_required
def students():
    # ... existing code ...
```

**Definition of Done:**

- [ ] login.html template created
- [ ] /login GET route implemented
- [ ] /login POST route implemented with authentication
- [ ] /logout route implemented
- [ ] @login_required added to protected routes
- [ ] Flash messages for login/logout
- [ ] Manual testing: Login/logout flow works
- [ ] All tests pass
- [ ] Code reviewed

---

### TASK-013: PostgreSQL Migration Planning

**Risk Addressed:** Performance 2.3 (SQLite Concurrency Limits)  
**Priority:** 🔴 **HIGH**  
**Effort:** 6h  
**Dependencies:** None  
**Blocked By:** None  
**Owner:** TBD  

**Description:**

Plan PostgreSQL migration including schema conversion, data migration strategy, dependency updates, and rollback plan. Create detailed migration runbook with step-by-step instructions.

**Acceptance Criteria:**

- [ ] Document PostgreSQL schema (tables, indexes, constraints)
- [ ] Create migration script (Python): Create PostgreSQL tables
- [ ] Create data migration script: Copy data from SQLite to PostgreSQL
- [ ] Test migration on copy of production data
- [ ] Create rollback procedure
- [ ] Update requirements.txt with psycopg2
- [ ] Create configuration for PostgreSQL connection string
- [ ] Document connection pool settings
- [ ] Estimate downtime for migration
- [ ] Create pre-migration checklist
- [ ] Create post-migration verification checklist

**Migration Plan:**

```
Pre-Migration:
1. Backup SQLite database
2. Notify users of maintenance window
3. Stop Flask app
4. Set up PostgreSQL instance

Migration:
1. Create PostgreSQL tables from schema
2. Run data migration script (SQLite → PostgreSQL)
3. Verify record counts match
4. Create indexes on PostgreSQL
5. Update Flask config to use PostgreSQL

Post-Migration:
1. Start Flask app
2. Test all routes work
3. Verify data integrity (run queries, spot check)
4. Monitor for errors for 1 hour
5. Keep SQLite backup for 30 days

Rollback (if issues):
1. Stop Flask app
2. Restore SQLite backup
3. Update config to use SQLite
4. Start Flask app
```

**Definition of Done:**

- [ ] PostgreSQL schema designed and documented
- [ ] Migration script created and tested
- [ ] Data migration script created and tested
- [ ] Rollback procedure documented
- [ ] requirements.txt updated (psycopg2 added)
- [ ] Migration runbook created
- [ ] Pre/post-migration checklists created
- [ ] Estimated downtime calculated

---

### TASK-014: Execute PostgreSQL Migration

**Risk Addressed:** Performance 2.3 (SQLite Concurrency Limits)  
**Priority:** 🔴 **HIGH**  
**Effort:** 20h  
**Dependencies:** TASK-013 (Planning)  
**Blocked By:** TASK-013  
**Owner:** TBD  

**Description:**

Execute PostgreSQL migration including setting up PostgreSQL instance, creating schema, migrating data, updating Flask configuration, testing, and establishing production deployment on PostgreSQL.

**Acceptance Criteria:**

- [ ] PostgreSQL server set up (local dev or cloud)
- [ ] PostgreSQL database created: students_db
- [ ] PostgreSQL user created with proper permissions
- [ ] Schema created: students table, users table
- [ ] Indexes created on frequently searched columns
- [ ] Foreign key constraints added
- [ ] Data migrated from SQLite to PostgreSQL
- [ ] Record counts verified (SQLite count == PostgreSQL count)
- [ ] Data integrity spot-checked (random sampling of rows)
- [ ] Flask configuration updated with PostgreSQL connection
- [ ] Connection pooling configured
- [ ] All tests pass against PostgreSQL
- [ ] App started and manual testing performed
- [ ] Verify login/registration/search works on PostgreSQL
- [ ] Performance testing: Query execution times acceptable
- [ ] SQLite backup retained for 30 days
- [ ] Rollback procedure tested (restore SQLite)

**Configuration:**

```python
# config.py (updated for PostgreSQL)
import os

class Config:
    # ... existing config ...
    DATABASE_URL = os.environ.get("DATABASE_URL", 
                   "postgresql://user:password@localhost/students_db")

# .env (updated)
DATABASE_URL=postgresql://students_user:password@localhost:5432/students_db
```

**Migration Steps:**

```bash
# 1. Install PostgreSQL client
pip install psycopg2-binary

# 2. Create PostgreSQL database
createdb students_db

# 3. Create PostgreSQL user
createuser students_user -P

# 4. Grant privileges
psql -d students_db -c "GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO students_user;"

# 5. Run migration script (Python)
python scripts/migrate_sqlite_to_postgres.py

# 6. Verify migration
psql -d students_db -U students_user
# Run: SELECT COUNT(*) FROM students;  [should match SQLite count]
```

**Definition of Done:**

- [ ] PostgreSQL set up and tested
- [ ] All data migrated and verified
- [ ] Flask app running on PostgreSQL
- [ ] All tests pass
- [ ] Performance acceptable
- [ ] Rollback procedure tested
- [ ] Documentation updated
- [ ] Code reviewed

---

### TASK-015: Email Verification Workflow

**Risk Addressed:** Security 1.3 (Email Verification Missing)  
**Priority:** 🔴 **HIGH**  
**Effort:** 12h  
**Dependencies:** TASK-012 (Login infrastructure)  
**Blocked By:** TASK-012  
**Owner:** TBD  

**Description:**

Implement email verification workflow requiring users to confirm their email address before records become active. Generate verification tokens, send emails via Flask-Mail, and track verification status.

**Acceptance Criteria:**

- [ ] Add Flask-Mail to requirements.txt
- [ ] Update students table schema:
  - [ ] email_verified (BOOLEAN, default FALSE)
  - [ ] verification_token (TEXT, nullable)
  - [ ] token_expiry (DATETIME, nullable)
- [ ] Update registration flow:
  - [ ] Student registers with email
  - [ ] System generates verification token (secret, random)
  - [ ] Email sent with verification link: /verify/<token>
  - [ ] Record marked as email_verified=FALSE
  - [ ] Flash message: "Verification email sent. Check your inbox."
- [ ] Implement GET /verify/<token>:
  - [ ] Validate token exists and not expired
  - [ ] Update email_verified=TRUE
  - [ ] Delete verification_token
  - [ ] Flash: "Email verified successfully!"
  - [ ] Redirect to login
- [ ] Implement POST /resend-verification:
  - [ ] Resend verification email if token expired
- [ ] Configure Flask-Mail with SMTP settings
- [ ] Create email template (HTML with verification link)
- [ ] Test email sending (mock or real SMTP)
- [ ] Unverified students cannot login (optional, configurable)

**Implementation Notes:**

```python
# database.py (schema changes)
def init_db():
    with get_connection() as conn:
        conn.execute("""
            ALTER TABLE students 
            ADD COLUMN email_verified BOOLEAN DEFAULT FALSE
        """)
        conn.execute("""
            ALTER TABLE students 
            ADD COLUMN verification_token TEXT
        """)
        conn.execute("""
            ALTER TABLE students 
            ADD COLUMN token_expiry DATETIME
        """)

# app.py (Flask-Mail setup)
from flask_mail import Mail, Message
import secrets

app.config['MAIL_SERVER'] = os.environ.get("MAIL_SERVER")
app.config['MAIL_PORT'] = os.environ.get("MAIL_PORT", 587)
app.config['MAIL_USE_TLS'] = os.environ.get("MAIL_USE_TLS", True)
app.config['MAIL_USERNAME'] = os.environ.get("MAIL_USERNAME")
app.config['MAIL_PASSWORD'] = os.environ.get("MAIL_PASSWORD")
app.config['MAIL_DEFAULT_SENDER'] = os.environ.get("MAIL_DEFAULT_SENDER")

mail = Mail(app)

@app.route("/verify/<token>", methods=["GET"])
def verify_email(token):
    """Verify email with token."""
    student = get_student_by_verification_token(token)
    
    if not student:
        flash("Invalid verification link.", "danger")
        return redirect(url_for("index"))
    
    if datetime.fromisoformat(student['token_expiry']) < datetime.now():
        flash("Verification link expired. Request new link.", "danger")
        return redirect(url_for("login"))
    
    verify_student_email(student['id'])
    flash("Email verified successfully! You can now login.", "success")
    return redirect(url_for("login"))

def send_verification_email(email, student_name, token):
    """Send verification email."""
    verification_link = url_for('verify_email', token=token, _external=True)
    msg = Message(
        subject="Verify Your Email - Student Registration",
        recipients=[email],
        html=render_template("email/verify_email.html",
                           name=student_name,
                           verification_link=verification_link)
    )
    mail.send(msg)
```

**Definition of Done:**

- [ ] Flask-Mail configured and tested
- [ ] Database schema updated with verification fields
- [ ] Registration flow creates verification token and sends email
- [ ] /verify/<token> route verifies email
- [ ] Email template created (HTML)
- [ ] Token generation and validation works
- [ ] Token expiry enforced (24 hours)
- [ ] Manual testing: Complete email verification flow
- [ ] All tests pass
- [ ] Code reviewed

---

### TASK-016: PostgreSQL Testing & Tuning

**Risk Addressed:** Performance 2.3 (SQLite Concurrency Limits)  
**Priority:** 🟡 **MEDIUM**  
**Effort:** 8h  
**Dependencies:** TASK-014 (PostgreSQL Migration)  
**Blocked By:** TASK-014  
**Owner:** TBD  

**Description:**

Test PostgreSQL deployment for correctness, performance, and concurrency. Run load tests, verify concurrent user handling, optimize slow queries, and establish performance baselines.

**Acceptance Criteria:**

- [ ] All existing tests pass on PostgreSQL
- [ ] Manual functional testing of all routes
- [ ] Concurrent user load test (simulate 50+ users)
- [ ] Verify no "database is locked" errors under load
- [ ] Profile slow queries and optimize
- [ ] Query execution times < 100ms for typical queries
- [ ] Connection pool settings tuned
- [ ] Verify backup/restore procedures work on PostgreSQL
- [ ] Document performance baselines
- [ ] Document scaling recommendations

**Load Testing:**

```python
# scripts/load_test.py
import concurrent.futures
import requests
import time

BASE_URL = "http://localhost:5000"

def register_student(email):
    """Simulate student registration."""
    data = {
        "first_name": "Test",
        "last_name": "User",
        "email": email,
        "course": "CS",
        "date_of_birth": "2000-01-01"
    }
    response = requests.post(f"{BASE_URL}/register", data=data)
    return response.status_code == 302  # Redirect after success

def run_load_test(num_concurrent=50):
    """Run concurrent registrations."""
    with concurrent.futures.ThreadPoolExecutor(max_workers=num_concurrent) as executor:
        futures = [executor.submit(register_student, f"user{i}@test.com") 
                   for i in range(num_concurrent)]
        results = [f.result() for f in concurrent.futures.as_completed(futures)]
    
    success_count = sum(results)
    print(f"Registrations: {success_count}/{num_concurrent} successful")

if __name__ == "__main__":
    run_load_test(50)
```

**Definition of Done:**

- [ ] All tests pass on PostgreSQL
- [ ] Manual testing complete (all routes work)
- [ ] Load test executed successfully (50+ concurrent)
- [ ] No "database is locked" errors
- [ ] Slow queries identified and optimized
- [ ] Query times acceptable (< 100ms)
- [ ] Performance baselines documented
- [ ] Scaling recommendations documented

---

### TASK-017: Database Indexing Implementation

**Risk Addressed:** Performance 2.1 (Database Indexing)  
**Priority:** 🟡 **MEDIUM**  
**Effort:** 4h  
**Dependencies:** TASK-014 (PostgreSQL Migration)  
**Blocked By:** TASK-014  
**Owner:** TBD  

**Description:**

Create database indexes on frequently searched columns to optimize query performance. Add indexes for email, first_name, last_name, course, and username.

**Acceptance Criteria:**

- [ ] Create index on students.email
- [ ] Create index on students.last_name
- [ ] Create index on students.first_name
- [ ] Create index on students.course
- [ ] Create index on users.username
- [ ] Create composite index on (last_name, first_name) for sorting
- [ ] Verify indexes exist: SELECT * FROM pg_indexes WHERE schemaname = 'public'
- [ ] Performance test: Query time with index < query time without index
- [ ] Document index creation in migration script
- [ ] Monitor index growth (indexes use disk space)

**SQL:**

```sql
CREATE INDEX idx_student_email ON students(email);
CREATE INDEX idx_student_lastname ON students(last_name);
CREATE INDEX idx_student_firstname ON students(first_name);
CREATE INDEX idx_student_course ON students(course);
CREATE INDEX idx_student_name ON students(last_name, first_name);
CREATE INDEX idx_user_username ON users(username);
```

**Definition of Done:**

- [ ] All indexes created
- [ ] Indexes verified in database
- [ ] Performance benchmarks show improvement
- [ ] Documented in migration script
- [ ] Code reviewed

---

### TASK-018: Data Validation Rules Enhancement

**Risk Addressed:** Data Integrity 3.3 (Data Validation Rules)  
**Priority:** 🟡 **MEDIUM**  
**Effort:** 8h  
**Dependencies:** None  
**Blocked By:** None  
**Owner:** TBD  

**Description:**

Add comprehensive data validation for all student fields including phone number format, date of birth validity, course value validation, and field length limits.

**Acceptance Criteria:**

- [ ] Add validation for first_name:
  - [ ] Required (not empty)
  - [ ] Length: 1-100 characters
  - [ ] No leading/trailing spaces
- [ ] Add validation for last_name:
  - [ ] Required (not empty)
  - [ ] Length: 1-100 characters
  - [ ] No leading/trailing spaces
- [ ] Add validation for email:
  - [ ] Required (not empty)
  - [ ] Valid email format (@, domain)
  - [ ] Already checked at DB level (UNIQUE)
- [ ] Add validation for phone (if present):
  - [ ] Valid phone format (optional field)
  - [ ] Regex: ^\+?1?\d{9,15}$
- [ ] Add validation for date_of_birth (if present):
  - [ ] Valid date format (YYYY-MM-DD)
  - [ ] Not in future
  - [ ] Reasonable age (18-100 years old)
- [ ] Add validation for course:
  - [ ] Must be in predefined COURSES list
  - [ ] Not arbitrary text
- [ ] Database constraints added (CHECK clauses)
- [ ] Application validation in Flask
- [ ] Error messages user-friendly
- [ ] Unit tests for validation

**Implementation:**

```python
# database.py (add constraints)
def init_db():
    with get_connection() as conn:
        # ... existing table creation ...
        conn.execute("""
            ALTER TABLE students 
            ADD CHECK (LENGTH(first_name) > 0 AND LENGTH(first_name) <= 100)
        """)
        conn.execute("""
            ALTER TABLE students 
            ADD CHECK (course IN ('Computer Science', 'IT', 'Data Science', 'Cybersecurity', 'Software Engineering'))
        """)

# app.py (validation helper)
def validate_registration_form(form):
    """Validate student registration form."""
    errors = []
    
    first_name = form.get("first_name", "").strip()
    if not first_name or len(first_name) > 100:
        errors.append("First name required (1-100 characters)")
    
    last_name = form.get("last_name", "").strip()
    if not last_name or len(last_name) > 100:
        errors.append("Last name required (1-100 characters)")
    
    email = form.get("email", "").strip()
    if not email or "@" not in email:
        errors.append("Valid email required")
    
    phone = form.get("phone", "").strip()
    if phone and not re.match(r'^\+?1?\d{9,15}$', phone):
        errors.append("Phone number must be valid")
    
    dob = form.get("date_of_birth", "").strip()
    if dob:
        try:
            dob_date = datetime.strptime(dob, "%Y-%m-%d")
            if dob_date > datetime.now():
                errors.append("Date of birth cannot be in future")
            age = (datetime.now() - dob_date).days // 365
            if age < 18 or age > 100:
                errors.append("Age must be between 18 and 100")
        except ValueError:
            errors.append("Date of birth must be YYYY-MM-DD format")
    
    course = form.get("course", "").strip()
    if course not in COURSES:
        errors.append(f"Course must be one of: {', '.join(COURSES)}")
    
    return errors
```

**Definition of Done:**

- [ ] All validation rules implemented
- [ ] Database constraints added
- [ ] Flask validation implemented
- [ ] Error messages user-friendly
- [ ] Unit tests for validation pass
- [ ] Manual testing confirms validation works
- [ ] Code reviewed

---

### TASK-019: Audit Logging Implementation

**Risk Addressed:** Compliance 7.2 (Audit Logging)  
**Priority:** 🟡 **MEDIUM**  
**Effort:** 12h  
**Dependencies:** TASK-014 (PostgreSQL Migration)  
**Blocked By:** TASK-014  
**Owner:** TBD  

**Description:**

Implement audit logging to track all changes to student records including create, update, delete operations with who, when, and what changed. Store audit log in database for compliance and investigation.

**Acceptance Criteria:**

- [ ] Create audit_logs table with schema:
  - [ ] id, student_id, action, changed_by, timestamp, old_values, new_values
- [ ] Log all CREATE operations (registration)
- [ ] Log all UPDATE operations (editing student)
- [ ] Log all DELETE operations (deleting student)
- [ ] Store old and new values as JSON
- [ ] Track user who made change (admin/system)
- [ ] Timestamp in UTC ISO 8601 format
- [ ] Create audit log viewer for admin
- [ ] Implement audit_log() function in database.py
- [ ] Call audit_log() after every CRUD operation
- [ ] Test: Verify audit entries created for each operation
- [ ] Test: Verify old and new values captured correctly
- [ ] Ensure sensitive data not logged (passwords)

**Schema:**

```sql
CREATE TABLE audit_logs (
    id SERIAL PRIMARY KEY,
    student_id INTEGER REFERENCES students(id),
    action TEXT NOT NULL,  -- 'CREATE', 'UPDATE', 'DELETE'
    changed_by TEXT NOT NULL,  -- username or 'system'
    timestamp TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    old_values JSONB,  -- JSON of before values
    new_values JSONB,  -- JSON of after values
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Implementation:**

```python
# database.py
import json

def audit_log(student_id, action, changed_by, old_values=None, new_values=None):
    """Log audit event for compliance."""
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO audit_logs 
            (student_id, action, changed_by, old_values, new_values)
            VALUES (%s, %s, %s, %s, %s)
        """, (student_id, action, changed_by,
              json.dumps(old_values) if old_values else None,
              json.dumps(new_values) if new_values else None))
        conn.commit()

def create_student(...):
    with get_connection() as conn:
        # ... existing INSERT ...
        new_values = {
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
            # ... all fields ...
        }
        audit_log(student_id, "CREATE", "system", old_values=None, new_values=new_values)

# app.py (admin view)
@app.route("/admin/audit-log")
@login_required
def view_audit_log():
    """View audit log of all changes."""
    logs = conn.execute(
        "SELECT * FROM audit_logs ORDER BY timestamp DESC LIMIT 100"
    ).fetchall()
    return render_template("audit_log.html", logs=logs)
```

**Definition of Done:**

- [ ] audit_logs table created
- [ ] audit_log() function implemented
- [ ] CRUD operations log audit entries
- [ ] Audit viewer accessible to admin
- [ ] Manual testing: Verify audit entries created
- [ ] Old/new values captured and verified
- [ ] Tests pass
- [ ] Code reviewed

---

### TASK-020: Monitoring & Observability Setup

**Risk Addressed:** Operability 6.3 (Monitoring & Observability)  
**Priority:** 🟡 **MEDIUM**  
**Effort:** 12h  
**Dependencies:** TASK-004 (Error Logging)  
**Blocked By:** TASK-004  
**Owner:** TBD  

**Description:**

Implement request logging, error tracking, and basic monitoring. Add health check endpoint, request timing middleware, and error tracking with Sentry.

**Acceptance Criteria:**

- [ ] Add request logging middleware:
  - [ ] Log all requests: method, path, status, response time
  - [ ] Format: timestamp, method, path, status, duration_ms
  - [ ] Example: [2026-06-23 10:30:45] GET /students 200 45ms
- [ ] Implement /health endpoint:
  - [ ] Returns {"status": "healthy"} if database online
  - [ ] Returns {"status": "unhealthy"} if database offline
- [ ] Add response time tracking:
  - [ ] Measure request duration
  - [ ] Log slow requests (> 500ms)
  - [ ] Log errors and exceptions
- [ ] Integrate Sentry for error tracking (optional):
  - [ ] Send exceptions to Sentry dashboard
  - [ ] Track error frequency and trends
- [ ] Create monitoring dashboard (optional):
  - [ ] Show request counts, response times, error rates
  - [ ] Update in real-time
- [ ] Document monitoring setup
- [ ] Test health check endpoint
- [ ] Verify logs are being written

**Implementation:**

```python
# app.py (request logging middleware)
from datetime import datetime
import time

@app.before_request
def before_request():
    request.start_time = time.time()

@app.after_request
def after_request(response):
    elapsed = time.time() - request.start_time
    logger.info(f"{request.method} {request.path} {response.status_code} {elapsed*1000:.1f}ms")
    
    if elapsed > 0.5:  # Log slow requests
        logger.warning(f"SLOW REQUEST: {request.path} took {elapsed:.2f}s")
    
    return response

# Health check endpoint
@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint."""
    try:
        get_connection().execute("SELECT 1")
        return {"status": "healthy", "timestamp": datetime.now().isoformat()}, 200
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        return {"status": "unhealthy", "error": str(e)}, 503

# Sentry integration (optional)
import sentry_sdk
from sentry_sdk.integrations.flask import FlaskIntegration

sentry_sdk.init(
    dsn=os.environ.get("SENTRY_DSN"),
    integrations=[FlaskIntegration()],
    traces_sample_rate=0.1
)
```

**Definition of Done:**

- [ ] Request logging middleware implemented
- [ ] /health endpoint created and tested
- [ ] Response times tracked and slow requests logged
- [ ] Error tracking functional
- [ ] Monitoring dashboard accessible (if implemented)
- [ ] Documentation updated
- [ ] Manual testing: Verify logs and health endpoint
- [ ] Code reviewed

---

### TASK-021: GDPR Compliance Assessment

**Risk Addressed:** Compliance 7.1 (GDPR Compliance)  
**Priority:** 🟡 **MEDIUM**  
**Effort:** 4h  
**Dependencies:** None  
**Blocked By:** None  
**Owner:** TBD (Legal/Compliance)  

**Description:**

Assess GDPR applicability to the student registration system. Determine if system processes personal data of EU residents and what compliance measures are required.

**Acceptance Criteria:**

- [ ] Answer key questions:
  - [ ] Is this system internet-facing or internal-only?
  - [ ] Will it process data of EU residents?
  - [ ] Is email used for marketing?
  - [ ] Are there third-party data processors?
- [ ] Document assessment in architecture.md
- [ ] If GDPR applicable:
  - [ ] Document personal data collected (name, email, DOB)
  - [ ] Document data retention period
  - [ ] Document rights to be implemented (access, deletion, portability)
  - [ ] Identify lawful basis for processing
  - [ ] Document data processing agreement (if using cloud)
- [ ] If GDPR not applicable:
  - [ ] Document reasoning
  - [ ] Record decision for future reference
- [ ] Create compliance checklist
- [ ] Identify next actions/tasks

**GDPR Assessment Questions:**

```
1. Is this system internet-facing (public) or internal only?
   → Internal/Local: GDPR likely not applicable
   → Internet-facing: GDPR likely applies (if EU users)

2. Who are the users?
   → Internal employees: GDPR may not apply (employee exemption)
   → Public students: GDPR applies if EU residents

3. What data is collected?
   → Name, email, DOB, phone, course
   → All personal data, covered by GDPR

4. What is the purpose?
   → Student registration and management
   → Lawful basis: Legitimate interest (education) or Consent

5. How long is data retained?
   → Indefinitely? Violates GDPR (data minimization)
   → Need retention policy
```

**Definition of Done:**

- [ ] Assessment questions answered
- [ ] GDPR applicability determined
- [ ] Compliance assessment documented in architecture.md
- [ ] Checklist created if GDPR applicable
- [ ] Next steps/tasks identified

---

### TASK-022: Right to Forgotten & Data Portability

**Risk Addressed:** Compliance 7.1, 7.2 (GDPR Compliance)  
**Priority:** 🟡 **MEDIUM**  
**Effort:** 12h  
**Dependencies:** TASK-021 (GDPR Assessment - if applicable)  
**Blocked By:** TASK-021 (if GDPR applies)  
**Owner:** TBD  

**Description:**

Implement GDPR-required features for Right to be Forgotten (Article 17) and Data Portability (Article 20). Allow users to request deletion of their data and export of their data in portable format.

**Acceptance Criteria (if GDPR applies):**

- [ ] Implement GET /api/students/<id>/delete-my-data endpoint:
  - [ ] Verify user owns this data (authentication check)
  - [ ] Delete student record and related audit logs
  - [ ] Log deletion event
  - [ ] Return 204 No Content on success
- [ ] Implement GET /api/students/<id>/export endpoint:
  - [ ] Return student's data as JSON
  - [ ] Include all fields: name, email, DOB, phone, course, registered_date
  - [ ] Allow export as JSON or CSV
  - [ ] Verify user owns this data
- [ ] Create Privacy Policy page (privacy.html):
  - [ ] List what data is collected
  - [ ] List how data is used
  - [ ] List user rights (access, deletion, portability)
  - [ ] List retention periods
  - [ ] Provide contact info for privacy inquiries
- [ ] Add "Data Subject Rights" section to user dashboard
- [ ] Verify deletion works (data removed from database)
- [ ] Verify export works (complete data returned)
- [ ] Test access controls (user A cannot delete user B)

**Implementation:**

```python
# app.py (Right to be Forgotten)
@app.route("/api/students/<id>/delete-my-data", methods=["POST"])
@login_required
def delete_my_data(id):
    """Allow user to request deletion (GDPR Article 17)."""
    student = get_student_by_id(id)
    
    # Verify ownership or admin
    if current_user.id != id and current_user.role != 'ADMIN':
        return {"error": "Unauthorized"}, 403
    
    if not student:
        return {"error": "Not found"}, 404
    
    # Delete student data
    delete_student(id)
    
    # Log deletion
    audit_log(id, "DELETE (GDPR Right to Forgotten)", current_user.username)
    logger.info(f"Student {id} data deleted per GDPR request")
    
    flash("Your data has been permanently deleted.", "success")
    return redirect(url_for("index"))

# Data Portability
@app.route("/api/students/<id>/export", methods=["GET"])
@login_required
def export_my_data(id):
    """Export user's data as JSON/CSV (GDPR Article 20)."""
    student = get_student_by_id(id)
    
    # Verify ownership or admin
    if current_user.id != id and current_user.role != 'ADMIN':
        return {"error": "Unauthorized"}, 403
    
    if not student:
        return {"error": "Not found"}, 404
    
    # Return as JSON
    return jsonify(dict(student))

# Privacy policy
@app.route("/privacy")
def privacy():
    return render_template("privacy.html")
```

**Definition of Done:**

- [ ] Delete endpoint implemented and tested
- [ ] Export endpoint implemented and tested
- [ ] Privacy policy page created
- [ ] Access controls verified
- [ ] Manual testing: Deletion and export work
- [ ] GDPR compliance verified
- [ ] Code reviewed

---

### TASK-023: Data Retention Policy Automation

**Risk Addressed:** Compliance 7.3 (Data Retention Policy)  
**Priority:** 🟡 **MEDIUM**  
**Effort:** 8h  
**Dependencies:** TASK-021 (GDPR Assessment)  
**Blocked By:** TASK-021  
**Owner:** TBD  

**Description:**

Implement automated data deletion based on retention policy. Delete old records (e.g., non-admitted students after 1 year) to comply with data minimization principles.

**Acceptance Criteria:**

- [ ] Define retention policy in config.py:
  - [ ] Active students: Retain indefinitely
  - [ ] Graduated students: Retain 7 years
  - [ ] Non-admitted students: Delete after 1 year
- [ ] Create cleanup script: scripts/cleanup_old_records.py
- [ ] Script deletes records older than retention period
- [ ] Script creates audit log entries for deleted records
- [ ] Script handles errors gracefully
- [ ] Test cleanup script on test data
- [ ] Schedule cleanup via cron job (daily at 2 AM)
- [ ] Monitor cleanup for errors
- [ ] Document cleanup procedure

**Implementation:**

```python
# config.py (retention policy)
class Config:
    # ... existing ...
    DATA_RETENTION = {
        "active_student": None,  # Indefinite
        "graduated_student": 7 * 365,  # 7 years in days
        "non_admitted": 365,  # 1 year
    }

# scripts/cleanup_old_records.py
import os
import sys
from datetime import datetime, timedelta
from database import get_connection, audit_log
from config import get_config

def cleanup_old_records():
    """Delete records older than retention period."""
    config = get_config()
    retention = config.DATA_RETENTION
    
    with get_connection() as conn:
        # Delete non-admitted students older than 1 year
        cutoff_date = (datetime.now() - timedelta(days=retention["non_admitted"])).isoformat()
        
        # First, audit log the deletion
        records = conn.execute(
            "SELECT id FROM students WHERE status = 'non_admitted' AND created_at < ?",
            (cutoff_date,)
        ).fetchall()
        
        for record in records:
            audit_log(record['id'], "AUTO_DELETE (retention policy)", "system")
        
        # Then delete
        conn.execute(
            "DELETE FROM students WHERE status = 'non_admitted' AND created_at < ?",
            (cutoff_date,)
        )
        conn.commit()
        
        print(f"Deleted {len(records)} old records (retention policy)")

if __name__ == "__main__":
    cleanup_old_records()
```

Cron job:
```bash
# Run daily at 2 AM
0 2 * * * cd /path/to/project && python scripts/cleanup_old_records.py >> logs/cleanup.log 2>&1
```

**Definition of Done:**

- [ ] Retention policy defined in config
- [ ] Cleanup script created and tested
- [ ] Cron job scheduled
- [ ] Manual testing: Script deletes old records
- [ ] Audit log entries created for deletions
- [ ] Documentation updated

---

### TASK-024: Graceful Degradation (Health Checks)

**Risk Addressed:** Availability 4.3 (Graceful Degradation)  
**Priority:** 🟡 **MEDIUM**  
**Effort:** 4h  
**Dependencies:** TASK-020 (Monitoring setup)  
**Blocked By:** TASK-020  
**Owner:** TBD  

**Description:**

Implement graceful error handling when database becomes unavailable. Add circuit breaker pattern to fail safely rather than showing raw error messages to users.

**Acceptance Criteria:**

- [ ] Add try-except around database operations
- [ ] Custom error handling for database connection failures
- [ ] User-friendly error message: "Service temporarily unavailable"
- [ ] Log detailed error for debugging
- [ ] Implement circuit breaker:
  - [ ] After 5 consecutive failures, fast-fail (return error without attempting DB call)
  - [ ] After 2 minutes, allow retry
- [ ] 503 Service Unavailable returned on database failure
- [ ] Health check endpoint (GET /health) implemented (TASK-020)
- [ ] Monitoring alerts on 503 errors
- [ ] Test: Stop database, verify graceful error handling

**Implementation:**

```python
# app.py (circuit breaker)
from functools import wraps
from datetime import datetime, timedelta

class CircuitBreaker:
    def __init__(self, failure_threshold=5, recovery_timeout=120):
        self.failure_count = 0
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout  # seconds
        self.last_failure_time = None
    
    def is_open(self):
        """Check if circuit is open (failing fast)."""
        if self.failure_count >= self.failure_threshold:
            if self.last_failure_time and \
               (datetime.now() - self.last_failure_time).seconds > self.recovery_timeout:
                # Recovery timeout elapsed; try again
                self.failure_count = 0
                return False
            return True
        return False
    
    def record_failure(self):
        self.failure_count += 1
        self.last_failure_time = datetime.now()
    
    def record_success(self):
        self.failure_count = 0

db_circuit_breaker = CircuitBreaker()

def db_operation(f):
    """Decorator for database operations with circuit breaker."""
    @wraps(f)
    def wrapper(*args, **kwargs):
        if db_circuit_breaker.is_open():
            logger.error("Circuit breaker open; fast-failing")
            raise Exception("Service temporarily unavailable")
        
        try:
            result = f(*args, **kwargs)
            db_circuit_breaker.record_success()
            return result
        except Exception as e:
            db_circuit_breaker.record_failure()
            logger.error(f"Database operation failed: {str(e)}")
            raise
    
    return wrapper

# Apply to key operations
@app.route("/students")
@login_required
@db_operation
def students():
    # ... existing code ...
```

**Definition of Done:**

- [ ] Circuit breaker pattern implemented
- [ ] Error handling for database failures
- [ ] User-friendly error messages
- [ ] Health check endpoint returns correct status
- [ ] Manual testing: Graceful error handling verified
- [ ] Tests pass
- [ ] Code reviewed

---

### TASK-025: Uptime SLA Definition & Monitoring

**Risk Addressed:** Availability 4.4 (Uptime SLA Definition)  
**Priority:** 🟡 **MEDIUM**  
**Effort:** 2h  
**Dependencies:** TASK-021 (GDPR Assessment - for scope)  
**Blocked By:** TASK-021  
**Owner:** TBD (Product/Management)  

**Description:**

Define production uptime SLA based on business requirements and monitoring infrastructure. Document acceptable downtime, maintenance windows, and incident response procedures.

**Acceptance Criteria:**

- [ ] Determine SLA target (99.0%, 99.5%, 99.9%)
- [ ] Document in architecture.md:
  - [ ] **Production SLA:** [target] uptime
  - [ ] **Maximum downtime:** [X] minutes/month
  - [ ] **Maintenance window:** [day/time]
  - [ ] **Support hours:** [hours]
  - [ ] **Incident response:** [procedure]
- [ ] Link SLA to monitoring (health checks, alerts)
- [ ] Calculate maximum downtime:
  - [ ] 99.0%: 8.7 hours/month
  - [ ] 99.5%: 21.6 minutes/month
  - [ ] 99.9%: 4.3 minutes/month
- [ ] Document maintenance window (e.g., Sundays 2-4 AM UTC)
- [ ] Create incident response procedure
- [ ] Document in operations manual

**SLA Example:**

```
# Production SLA

**Uptime Target:** 99.5%

**Maximum Downtime:** 21.6 minutes per month

**Maintenance Window:** Sundays 02:00-04:00 UTC
- Updates and patches deployed during this window
- Downtime during maintenance doesn't count against SLA

**Support Hours:** 24/7/365

**Incident Response:**
1. Alert triggered (health check fails)
2. On-call engineer notified
3. Initial response: Within 15 minutes
4. Investigation begins
5. Status update: Every 30 minutes
6. Resolution: Work until system restored
7. Post-incident review: Within 24 hours
```

**Definition of Done:**

- [ ] SLA target determined and documented
- [ ] Maximum downtime calculated
- [ ] Maintenance window defined
- [ ] Incident response procedure documented
- [ ] Architecture.md updated
- [ ] Approved by stakeholders

---

### TASK-026: Rate Limiting & CAPTCHA

**Risk Addressed:** Security 1.6 (Rate Limiting & CAPTCHA)  
**Priority:** 🟡 **MEDIUM**  
**Effort:** 12h  
**Dependencies:** TASK-012 (Login infrastructure)  
**Blocked By:** TASK-012  
**Owner:** TBD  

**Description:**

Implement rate limiting to prevent brute force attacks, registration spam, and DoS attacks. Add optional CAPTCHA to registration form to prevent bot registrations.

**Acceptance Criteria (if deployed to internet):**

- [ ] Implement rate limiting on /register:
  - [ ] Max 5 registrations per IP per hour
  - [ ] Returns 429 Too Many Requests if exceeded
- [ ] Implement rate limiting on /login:
  - [ ] Max 10 login attempts per IP per hour
  - [ ] Temporary lockout after max attempts
- [ ] Add CAPTCHA to registration form (reCAPTCHA v3):
  - [ ] Load reCAPTCHA script
  - [ ] Validate on server-side
  - [ ] Reject registrations with low CAPTCHA score
- [ ] Store rate limit data in Redis or in-memory
- [ ] Whitelist localhost/internal IPs
- [ ] Log rate limit violations
- [ ] Test: Verify rate limits enforced

**Implementation:**

```python
# app.py (rate limiting)
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

@app.route("/register", methods=["POST"])
@limiter.limit("5 per hour")  # 5 registrations per IP per hour
def register():
    # ... existing code ...

@app.route("/login", methods=["POST"])
@limiter.limit("10 per hour")  # 10 login attempts per IP per hour
def login():
    # ... existing code ...

# reCAPTCHA integration
import requests

def verify_recaptcha(token):
    """Verify reCAPTCHA token with Google."""
    secret_key = os.environ.get("RECAPTCHA_SECRET_KEY")
    response = requests.post(
        "https://www.google.com/recaptcha/api/siteverify",
        data={"secret": secret_key, "response": token}
    )
    data = response.json()
    return data.get("success", False) and data.get("score", 0) > 0.5
```

**Definition of Done:**

- [ ] Rate limiting library installed (Flask-Limiter)
- [ ] Rate limits configured
- [ ] /register rate limited to 5/hour
- [ ] /login rate limited to 10/hour
- [ ] CAPTCHA integration complete (if needed)
- [ ] Manual testing: Rate limits enforced
- [ ] Tests pass
- [ ] Code reviewed

---

### TASK-027: Caching Strategy (Redis)

**Risk Addressed:** Performance 2.4 (Caching Strategy)  
**Priority:** 🟡 **MEDIUM**  
**Effort:** 16h  
**Dependencies:** TASK-016 (PostgreSQL Testing)  
**Blocked By:** TASK-016  
**Owner:** TBD  

**Description:**

Implement caching layer using Redis to improve query performance for frequently accessed data (courses list, student counts, search results).

**Acceptance Criteria (if performance issues arise):**

- [ ] Set up Redis server (local or cloud)
- [ ] Install Flask-Caching library
- [ ] Cache /courses list (1-hour TTL)
- [ ] Cache student count (10-minute TTL)
- [ ] Cache search results (5-minute TTL)
- [ ] Implement cache invalidation on data changes
- [ ] Monitor cache hit/miss rates
- [ ] Performance before/after comparison
- [ ] Document caching strategy

**Implementation:**

```python
# app.py (Flask-Caching)
from flask_caching import Cache

cache = Cache(app, config={
    'CACHE_TYPE': 'redis',
    'CACHE_REDIS_URL': os.environ.get('REDIS_URL', 'redis://localhost:6379/0'),
    'CACHE_DEFAULT_TIMEOUT': 300  # 5 minutes
})

@app.route("/courses")
@cache.cached(timeout=3600)  # Cache for 1 hour
def get_courses():
    return jsonify(COURSES)

@app.route("/students")
@login_required
@cache.cached(timeout=600)  # Cache for 10 minutes
def students():
    # ... existing code ...

# Invalidate cache on data changes
@app.route("/students", methods=["POST"])
@login_required
def create_student():
    # ... existing code ...
    cache.delete("/students")  # Invalidate cache
    cache.delete("/students/count")
    return redirect(url_for("students"))
```

**Definition of Done:**

- [ ] Redis set up and tested
- [ ] Flask-Caching installed
- [ ] Caching implemented for key queries
- [ ] Cache invalidation working
- [ ] Performance improvement measured
- [ ] Cache hit/miss rates monitored
- [ ] Tests pass
- [ ] Code reviewed

---

### TASK-028: Advanced Monitoring/Alerting (Sentry)

**Risk Addressed:** Operability 6.3 (Monitoring & Observability)  
**Priority:** 🟡 **MEDIUM**  
**Effort:** 8h  
**Dependencies:** TASK-020 (Monitoring setup)  
**Blocked By:** TASK-020  
**Owner:** TBD  

**Description:**

Implement advanced error tracking and monitoring with Sentry for production visibility. Track exceptions, performance issues, and error trends.

**Acceptance Criteria:**

- [ ] Create Sentry account and project
- [ ] Install Sentry SDK: pip install sentry-sdk[flask]
- [ ] Configure Sentry in app.py
- [ ] Send exceptions automatically to Sentry
- [ ] Track error frequency and trends
- [ ] Set up alerts for critical errors (email notification)
- [ ] Configure performance monitoring (P95, P99 latency)
- [ ] Create dashboard for error tracking
- [ ] Document monitoring setup
- [ ] Test: Trigger error and verify Sentry receives it

**Implementation:**

```python
# app.py (Sentry integration)
import sentry_sdk
from sentry_sdk.integrations.flask import FlaskIntegration

sentry_sdk.init(
    dsn=os.environ.get("SENTRY_DSN"),
    integrations=[FlaskIntegration()],
    traces_sample_rate=0.1,  # 10% of transactions sampled
    release=os.environ.get("APP_VERSION", "1.0.0")
)

# Errors are automatically captured; no code changes needed
# But can also manually capture:
try:
    # ... some operation ...
except Exception as e:
    sentry_sdk.capture_exception(e)
```

**Definition of Done:**

- [ ] Sentry account and project created
- [ ] SDK installed and configured
- [ ] Exceptions tracked and visible in Sentry
- [ ] Alerts configured
- [ ] Dashboard accessible
- [ ] Manual testing: Error capture verified
- [ ] Documentation updated

---

## Risk Mitigation Timeline

```
Sprint 1 (Weeks 1-3):
├─ [====] TASK-001: .env Secrets (2h)
├─ [========] TASK-002: config.py (4h)
├─ [========] TASK-003: Backup Script (4h)
├─ [========] TASK-004: Error Logging (4h)
├─ [======] TASK-005: Runbook (3h)
├─ [================] TASK-006: Test Framework (8h)
├─ [============] TASK-007: Unit Tests (6h)
├─ [==] TASK-008: Dep. Security (2h)
└─ [=] TASK-009: Version Pinning (1h)
   Total: 34 hours (4.25 person-days)
   ✅ Sprint 1 Complete: Data backup in place; tests established

Sprint 2 (Weeks 4-7):
├─ [========] TASK-010: Auth Design (4h)
├─ [========] TASK-011: Users Table (4h)
├─ [================] TASK-012: Login/Logout (8h)
├─ [============] TASK-013: PostgreSQL Planning (6h)
├─ [============================] TASK-014: PostgreSQL Migration (20h)
├─ [========================] TASK-015: Email Verification (12h)
├─ [================] TASK-016: PostgreSQL Testing (8h)
├─ [========] TASK-017: Indexing (4h)
├─ [================] TASK-018: Data Validation (8h)
├─ [========================] TASK-019: Audit Logging (12h)
└─ [========================] TASK-020: Monitoring (12h)
   Total: 98 hours (12.25 person-days)
   ✅ Sprint 2 Complete: Production-ready for 50+ concurrent users

Sprint 3 (Weeks 8-10):
├─ [========] TASK-021: GDPR Assessment (4h)
├─ [========================] TASK-022: Right to Forgotten (12h)
├─ [================] TASK-023: Data Retention (8h)
├─ [========] TASK-024: Graceful Degradation (4h)
├─ [=] TASK-025: SLA Definition (2h)
├─ [========================] TASK-026: Rate Limiting (12h)
├─ [================================] TASK-027: Caching (16h)
└─ [================] TASK-028: Advanced Monitoring (8h)
   Total: 66 hours (8.25 person-days)
   ✅ Sprint 3 Complete: Enterprise-ready with compliance
```

---

## Critical Path Analysis

**Longest Dependency Chain (determines minimum project duration):**

```
TASK-010 (Auth Design)
  ↓ 4h
TASK-011 (Users Table)
  ↓ 4h
TASK-012 (Login/Logout)
  ↓ 8h
TASK-015 (Email Verification)
  ↓ 12h
Total: 28 hours = 3.5 days (with one developer)

Alternative Critical Path:
TASK-013 (PostgreSQL Plan)
  ↓ 6h
TASK-014 (PostgreSQL Migration)
  ↓ 20h
TASK-016 (PostgreSQL Testing)
  ↓ 8h
Total: 34 hours = 4.25 days (with one developer)

CRITICAL PATH = Max(28h, 34h) = 34 hours (4.25 days)
Sprint 2 duration: 4 weeks = 20 business days
Buffer: 20 days - 4.25 days = 15.75 days (plenty of slack)
```

---

## Blocked Tasks & Unblocking Actions

| Blocked Task | Depends On | Status | Unblocking Action | ETA |
|---|---|---|---|---|
| TASK-002 | TASK-001 | 🚫 Blocked | Complete .env setup | Week 1, 2h |
| TASK-004 | TASK-001 | 🚫 Blocked | Complete .env setup | Week 1, 2h |
| TASK-005 | TASK-003, 004 | 🚫 Blocked | Complete backup + logging | Week 2, 4h |
| TASK-006 | TASK-001 | 🚫 Blocked | Complete .env setup | Week 1, 2h |
| TASK-007 | TASK-006 | 🚫 Blocked | Complete test framework | Week 3, 8h |
| TASK-011 | TASK-010 | 🚫 Blocked | Complete auth design | Week 4, 4h |
| TASK-012 | TASK-011 | 🚫 Blocked | Complete users table | Week 4, 4h |
| TASK-014 | TASK-013 | 🚫 Blocked | Complete PostgreSQL plan | Week 4, 6h |
| TASK-015 | TASK-012 | 🚫 Blocked | Complete login routes | Week 5, 8h |
| TASK-016 | TASK-014 | 🚫 Blocked | Complete PostgreSQL migration | Week 6, 20h |
| TASK-017 | TASK-014 | 🚫 Blocked | Complete PostgreSQL migration | Week 6, 20h |
| TASK-019 | TASK-014 | 🚫 Blocked | Complete PostgreSQL migration | Week 6, 20h |
| TASK-020 | TASK-004 | 🚫 Blocked | Complete error logging | Week 2, 4h |
| TASK-022 | TASK-021 | 🚫 Blocked | Complete GDPR assessment | Week 8, 4h |
| TASK-023 | TASK-021 | 🚫 Blocked | Complete GDPR assessment | Week 8, 4h |
| TASK-024 | TASK-020 | 🚫 Blocked | Complete monitoring setup | Week 7, 12h |
| TASK-026 | TASK-012 | 🚫 Blocked | Complete login routes | Week 5, 8h |
| TASK-027 | TASK-016 | 🚫 Blocked | Complete PostgreSQL testing | Week 6, 8h |
| TASK-028 | TASK-020 | 🚫 Blocked | Complete monitoring setup | Week 7, 12h |

**High-Priority Unblocking Required (START of Sprint 1):**
- ✅ TASK-001 (.env) must complete by **Week 1, Day 2** to unblock 4 tasks (002, 004, 006, and enables Sprint 1 foundation)

**High-Priority Unblocking Required (MID Sprint 2):**
- ✅ TASK-013 (PostgreSQL Plan) must complete by **Week 4, Day 3** to unblock TASK-014
- ✅ TASK-010 (Auth Design) must complete by **Week 4, Day 1** to unblock TASK-011, 012

---

## Resource Allocation Recommendations

### Team Composition

**Option 1: Small Team (3 developers, recommended for MVP)**

| Role | Name | Sprint 1 | Sprint 2 | Sprint 3 | Allocation |
|---|---|---|---|---|---|
| Lead / Senior Dev | TBD | 50% | 70% | 30% | Architecture, auth, PostgreSQL |
| Backend Dev | TBD | 50% | 50% | 50% | Database, APIs, testing |
| Frontend / Full-Stack | TBD | 50% | 50% | 50% | UI, forms, compliance |
| **Total Capacity** | | 15 person-days/week | 15 person-days/week | 15 person-days/week | 60 person-days available |

**Workload per Sprint:**
- Sprint 1: 34 hours ÷ 3 devs ÷ 8 hours/day = **1.4 weeks** (41% utilization) ✅ Comfortable
- Sprint 2: 98 hours ÷ 3 devs ÷ 8 hours/day = **4.1 weeks** (102% utilization) ⚠️ Tight fit
- Sprint 3: 66 hours ÷ 3 devs ÷ 8 hours/day = **2.75 weeks** (69% utilization) ✅ Reasonable

**Recommendation for Sprint 2:** If possible, add 1 contractor for 2-3 weeks (PostgreSQL migration + email verification) to reduce utilization to 70%.

### Option 2: Solo Developer (Extended timeline)

| Phase | Timeline | Utilization |
|---|---|---|
| Sprint 1 (34 hours) | 1 week @ 100% | ✅ Feasible |
| Sprint 2 (98 hours) | 2.5 weeks @ 100% | ✅ Feasible (tight) |
| Sprint 3 (66 hours) | 1.7 weeks @ 100% | ✅ Feasible |
| **Total** | **5.2 weeks** | 100% (no buffer) |

**Risk:** If delays occur, entire project timeline slips.

### Task Assignment (Recommended 3-developer team)

**Sprint 1 Distribution:**

| Developer | Tasks | Hours | Effort |
|---|---|---|---|
| Lead | TASK-001, 002, 006 | 14h | Design & infrastructure |
| Backend | TASK-003, 004, 008, 009 | 11h | Database & security |
| Full-Stack | TASK-005, 007 | 9h | Testing & documentation |

**Sprint 2 Distribution:**

| Developer | Tasks | Hours | Effort |
|---|---|---|---|
| Lead | TASK-010, 011, 012, 013 | 32h | Authentication, PostgreSQL planning |
| Backend | TASK-014, 016, 017, 019 | 44h | **[HEAVY]** PostgreSQL migration, indexing, audit |
| Full-Stack | TASK-015, 018, 020 | 32h | Email verification, validation, monitoring |

**Note:** Backend developer carries PostgreSQL migration load (20h = 2.5 days). Consider pairing with contractor.

**Sprint 3 Distribution:**

| Developer | Tasks | Hours | Effort |
|---|---|---|---|
| Lead | TASK-021, 022, 025 | 18h | GDPR compliance |
| Backend | TASK-023, 024, 027 | 28h | Data retention, caching |
| Full-Stack | TASK-026, 028 | 20h | Rate limiting, monitoring |

---

## Success Criteria

✅ **All HIGH-priority risks have mitigation tasks in Sprint 1-2**  
✅ **No task has external blockers outside team control**  
✅ **Critical path identified (34 hours = 4.25 days) with 15+ days buffer**  
✅ **Resource allocation realistic (102% utilization in Sprint 2 manageable with contractor)**  
✅ **Backup strategy implemented by end of Sprint 1 (prevents data loss)**  
✅ **Authentication + Email verification implemented by end of Sprint 2 (before production)**  
✅ **PostgreSQL migration complete by end of Sprint 2 (removes concurrency limit)**  
✅ **All tasks have clear acceptance criteria**  
✅ **Sprint 1 achievable: 34 hours / 3 devs = 1.4 weeks (41% utilization)**  
✅ **Production deployment possible at end of Sprint 2**  

---

## Next Steps (Upon Approval)

### Week 0 (Before Sprint 1 Starts)

- [ ] 1. **Team review** of this implementation plan
- [ ] 2. **Obtain approvals** from stakeholders
- [ ] 3. **Task assignments:** Assign tasks to developers
- [ ] 4. **Create tickets:** In Jira/Azure DevOps/GitHub Issues
- [ ] 5. **Sprint planning:** Estimate tasks, assign story points
- [ ] 6. **Kick-off meeting:** Discuss dependencies and risks

### Sprint 1 Execution (Weeks 1-3)

- [ ] **Week 1:** TASK-001, 002, 006, 008, 009 (Foundation)
- [ ] **Week 2:** TASK-003, 004, 005 (Backup, logging, docs)
- [ ] **Week 3:** TASK-007 (Unit tests, 80%+ coverage)
- [ ] **Sprint 1 Review:** Verify all tasks complete, demo features

### Sprint 2 Execution (Weeks 4-7)

- [ ] **Week 4:** TASK-010, 011, 012, 013 (Auth design, PostgreSQL planning)
- [ ] **Week 5-6:** TASK-014, 015, 016, 017, 018 (PostgreSQL migration, email, indexing)
- [ ] **Week 7:** TASK-019, 020 (Audit logging, monitoring)
- [ ] **Sprint 2 Review:** Production deployment readiness assessment

### Sprint 3 Execution (Weeks 8-10)

- [ ] **Week 8:** TASK-021, 022 (GDPR compliance)
- [ ] **Week 9:** TASK-023, 024, 025, 026 (Data retention, rate limiting)
- [ ] **Week 10:** TASK-027, 028 (Caching, advanced monitoring)
- [ ] **Sprint 3 Review:** Enterprise-ready assessment

---

**Generated:** 2026-06-23  
**Plan Status:** ⏳ DRAFT — READY FOR USER APPROVAL  
**Confidence Level:** High (based on comprehensive design review)

---

## Approval Checklist

Before proceeding with implementation, please review and approve:

- [ ] **Executive Summary** — Understand overall approach and timeline
- [ ] **Sprint Breakdown** — Agree with prioritization (Sprint 1-3 sequence)
- [ ] **Task Details** — Acceptance criteria are clear and achievable
- [ ] **Critical Path** — Understand bottlenecks and dependencies
- [ ] **Resource Plan** — Agree with team composition and allocation
- [ ] **Risk Assessment** — Understand mitigations for each sprint
- [ ] **Unblocking Actions** — Know who/when to unblock tasks
- [ ] **Timeline** — 10-12 weeks acceptable for production readiness
- [ ] **Success Criteria** — Metrics are measurable and clear

---

