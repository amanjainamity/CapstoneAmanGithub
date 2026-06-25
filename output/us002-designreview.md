# Design Review — US-002: Administrator Views and Searches Student Records

Version: 1.0 | Date: 2026-06-24
Reviewer: Design Review Analyst

## Overall Assessment

APPROVED WITH CONDITIONS

The architecture is minimal, correct, and low-risk. One change to one
function in database.py closes the only identified gap (FR-003 column
coverage). Two LOW risks require mitigation notes before Stage 4.

---

## Risk Register

### RISK-001 — Search Input Not Length-Capped
Priority: 🟡 MEDIUM
Category: Security / Input Validation

What if: An administrator submits a search string of 10,000 characters?
Impact: SQLite executes a LIKE query against a very long pattern. No data
        breach risk (parameterized), but unnecessary CPU/memory load.
Mitigation: Truncate search input to 200 characters in app.py before
            passing to get_all_students(). One line change.
Status: Must be implemented in Stage 5.

---

### RISK-002 — date_of_birth Search Returns Unexpected Matches
Priority: 🟡 MEDIUM
Category: Functional Correctness

What if: Admin searches "1990" expecting students born in 1990, but
         also gets students whose phone number contains "1990"?
Impact: Unexpected search results — low severity, no data loss, but
        confusing UX. Acceptable for this sprint per scope agreement.
Mitigation: Document as known limitation in PR description. Columnar
            search scoping is a Sprint 3 enhancement.
Status: Accepted / documented. No code change required this sprint.

---

### RISK-003 — Parameter Count Mismatch
Priority: 🔴 HIGH
Category: Correctness / Runtime Error

What if: The WHERE clause is updated to 6 conditions but only 4
         parameters are passed in the tuple?
Impact: sqlite3.ProgrammingError at runtime — All Students page crashes.
Mitigation: The implementation must pass exactly 6 copies of `pattern`
            in the params tuple. This must be covered by a pytest test
            (assert param count equals placeholder count).
Status: Must be verified by a test in Stage 5 / Stage 7.

---

### RISK-004 — Existing Tests Break If Function Signature Changes
Priority: 🟡 MEDIUM
Category: Test Stability

What if: tests/test_smoke.py calls get_all_students() with assumptions
         about only 4 search columns?
Impact: Test suite breaks silently or gives false positives.
Mitigation: Update test_smoke.py to add search assertions covering
            phone and date_of_birth columns.
Status: Must be implemented in Stage 5 as part of the same batch.

---

## Risk Summary

| ID       | Priority | Status          | Action Required                  |
|----------|----------|-----------------|----------------------------------|
| RISK-001 | 🟡 MEDIUM | Must fix        | Add 200-char input cap in app.py |
| RISK-002 | 🟡 MEDIUM | Accepted        | Document in PR; no code change   |
| RISK-003 | 🔴 HIGH   | Must fix + test | Verify 6 params in tuple; add test |
| RISK-004 | 🟡 MEDIUM | Must fix        | Extend test_smoke.py search tests |

---

## Design Decisions Validated

- ✅ Parameterized SQL: LIKE ? placeholders — no injection risk
- ✅ Jinja2 auto-escaping: search term rendered safely in template
- ✅ Scope contained: single function, single file, no route changes
- ✅ Backward compatible: empty search still returns full list

---

## Conditions for Stage 4 Approval

1. RISK-001 mitigation (input length cap) must appear as a task in impl-plan.md
2. RISK-003 mitigation (param count test) must appear as a task in impl-plan.md
3. RISK-004 mitigation (extend test_smoke.py) must appear as a task in impl-plan.md
4. RISK-002 must be listed as a known limitation in the PR description
