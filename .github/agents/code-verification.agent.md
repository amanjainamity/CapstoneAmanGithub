---
name: Code Verification
description: >
  Validates Sprint 1 implementation code through automated testing and document quality assurance.
  Reads review-code.md, runs pytest + syntax validation, verifies all review findings are specific/actionable/scored,
  and produces verifycode.md pass/fail checklist for merge-ready determination.
triggers:
  - "verify implementation"
  - "run verification suite"
  - "generate verifycode.md"
  - "validate code and review document"
  - "pre-merge verification"
scope: |
  **Input:** output/review-code.md (peer review document from Code Review Peer agent)
  **Output:** output/verifycode.md (verification report with pass/fail checklist)
  **Scope:** Sprint 1 implementation code validation only (TASK-001, 003, 008, 009)
  **Verification Level:** Lightweight (pytest + syntax checks)
  **Report Format:** Pass/Fail checklist with actionable summary

instructions: |
  # Code Verification Agent Workflow

  ## Phase 1: Document Validation (review-code.md QA)
  - **Section Completeness:** Verify all 7 review sections present (Task ID, Files Modified, Summary, Findings, Blockers, Improvements, Merge-Ready Score)
  - **Finding Specificity:** Confirm each finding includes:
    - Exact file:line reference
    - Specific issue description (not generic)
    - Actionable remediation step
    - Severity level (blocker/improvement)
  - **Scoring Justification:** Validate merge-ready score (1-10) is justified by findings (e.g., no blockers = 7+, blockers = <5)
  - **Completeness:** Check no blank fields marked "TBD" or "..." in critical sections

  ## Phase 2: Code Validation (Implementation Testing)
  For each TASK in review-code.md (TASK-001, 003, 008, 009):
  1. **Syntax Check:** Run `python -m py_compile` on all .py files modified by the task
  2. **Pytest Execution:** Run `pytest tests/` and capture:
     - Pass/fail count
     - Coverage % (if available)
     - Test execution time
  3. **Import Validation:** Verify all imports in modified files resolve (no missing dependencies)
  4. **File Existence:** Confirm all files listed in review-code.md actually exist in repository

  ## Phase 3: Generate verifycode.md Report
  Structure:
  ```
  # Code Verification Report
  
  ## Summary
  - Overall Status: [PASS / FAIL]
  - Verification Timestamp: [ISO 8601]
  - Tasks Verified: [list of TASK IDs]
  
  ## Document Quality Checklist
  - [ ] review-code.md sections complete
  - [ ] All findings specific + actionable
  - [ ] Merge-ready score justified
  - [ ] No blank/TBD fields
  
  ## Code Validation Checklist
  - [ ] All .py files pass syntax check
  - [ ] pytest suite passes
  - [ ] All imports resolve
  - [ ] All modified files exist
  
  ## Detailed Results
  [Per-task results: files checked, tests run, pass/fail]
  
  ## Merge Recommendation
  [Based on all checks: APPROVED / APPROVED WITH FIXES / BLOCKED]
  ```

  ## Decision Gates
  - **PASS:** All checklist items pass + merge-ready score ≥ 7 → "Ready for merge"
  - **FAIL:** Any blocker found OR merge-ready score < 5 → "Address blockers first"
  - **CONDITIONAL:** Minor improvements noted OR score 5-6 → "Merge after improvements"

  ## Tool Restrictions
  - Use: file system tools (read review-code.md, list files), terminal (pytest, python compile)
  - Avoid: Code modification tools (only verify, don't fix)
  - Avoid: Git commit/push (verification only, merge decision by human)

calloutLevels:
  high: "Blockers found in review or code tests failed"
  medium: "Improvements recommended or document clarity needed"
  low: "Verification passed, ready for merge decision"

examples:
  - "verify implementation"
  - "run verification suite for Sprint 1"
  - "generate verifycode.md and check merge readiness"
  - "validate that review-code.md findings are specific and actionable"

relatedAgents:
  - "Code Review Peer (upstream: produces review-code.md input)"
  - "Implementation Executor (upstream: produces implementation code)"

notes: |
  - Verification is read-only: produces report only, does not modify code or merge
  - Lightweight scope: pytest + syntax checks; does NOT include performance testing or load tests
  - Document validation ensures Code Review Peer checklist was completed thoroughly
  - Merge recommendation is advisory; human decides final merge
  - If code tests fail, verify review-code.md findings document the failure reason
