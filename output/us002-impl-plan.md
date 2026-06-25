# Implementation Plan — US-002: Administrator Views and Searches Student Records

Version: 1.0 | Date: 2026-06-24

## Sprint Breakdown

### Sprint 1 — Single Batch (all tasks independent, no blockers)

All tasks target one file each and have no inter-dependencies.
Implement as a single batch.

---

## Task List

### TASK-US002-001 — Extend search to 6 columns in database.py
Priority: 🔴 HIGH (closes FR-003 gap; mitigates RISK-003)
File: database.py
Function: get_all_students(search=None)
Effort: 15 min

Change:
  Expand the WHERE clause from 4 LIKE conditions to 6,
  adding `phone` and `date_of_birth`.
  Params tuple must contain exactly 6 copies of `pattern`.

  Before:
    WHERE first_name LIKE ? OR last_name LIKE ?
       OR email LIKE ? OR course LIKE ?
    params = (pattern, pattern, pattern, pattern)

  After:
    WHERE first_name LIKE ? OR last_name LIKE ?
       OR email LIKE ? OR course LIKE ?
       OR phone LIKE ? OR date_of_birth LIKE ?
    params = (pattern, pattern, pattern, pattern, pattern, pattern)

Acceptance: All 6 AC from requirements.md pass. Page does not crash.

---

### TASK-US002-002 — Add 200-character search input cap in app.py
Priority: 🟡 MEDIUM (mitigates RISK-001)
File: app.py
Function: students() route
Effort: 5 min

Change:
  After reading request.args.get("q", "").strip(),
  truncate to 200 characters.

  Before:
    search = request.args.get("q", "").strip()

  After:
    search = request.args.get("q", "").strip()[:200]

Acceptance: Search input > 200 chars is silently truncated; no error raised.

---

### TASK-US002-003 — Extend test_smoke.py with search coverage tests
Priority: 🟡 MEDIUM (mitigates RISK-003 + RISK-004)
File: tests/test_smoke.py
Effort: 20 min

New test cases to add inside a new TestSearch class:
  - test_search_by_first_name
  - test_search_by_last_name
  - test_search_by_email
  - test_search_by_course
  - test_search_by_phone
  - test_search_by_date_of_birth
  - test_search_no_results_message
  - test_search_empty_returns_all
  - test_search_input_length_cap (>200 chars returns results, no crash)

Acceptance: All 9 new tests pass. pytest suite stays green.

---

## Dependency Graph

  TASK-US002-001  (database.py)  ──┐
  TASK-US002-002  (app.py)       ──┼──► Single Batch → Code Review → Verify → PR
  TASK-US002-003  (test_smoke.py)──┘

  No blocking dependencies. All three can be implemented together.

---

## Files Changed Summary

| File | Task | Change |
|------|------|--------|
| database.py | TASK-US002-001 | Extend WHERE clause to 6 columns |
| app.py | TASK-US002-002 | Truncate search input to 200 chars |
| tests/test_smoke.py | TASK-US002-003 | Add 9 search test cases |

## Known Limitation (RISK-002 — Accepted)
Searching "1990" may return students whose phone number contains "1990"
in addition to those born in 1990. Cross-column matches are a known
limitation of the broad search design. Columnar search scoping is
deferred to Sprint 3. This will be documented in the PR description.
