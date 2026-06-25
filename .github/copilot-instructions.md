# GitHub Copilot — SDLC Pipeline Instructions

This file governs how GitHub Copilot must behave in this repository.
All work follows a strict, gated SDLC pipeline using the agents defined in `.github/agents/`.
Every stage must complete before the next begins. No stage may be skipped.

---

## Pipeline Overview

```
Stage 1 → Stage 2 → Stage 3 → Stage 4 → Stage 5 → Stage 6 → Stage 7 → Stage 8
 [REQ]    [ARCH]   [REVIEW]  [PLAN]    [EXEC]    [CODE      [VERIFY]  [PR]
                                                  REVIEW]
```

Each stage has a **required input**, a **required output**, and a **human approval gate**.
Copilot must never advance past a gate without explicit user confirmation.

---

## Stage 1 — Requirements Analysis

**Agent:** `Requirements Analyst`  
**Trigger phrases:** "read user story", "clarify requirements", "capture requirements", "requirements from Word document", "requirements.md"  
**Input:** Word document in `Requirement Story/` folder  
**Output:** `output/requirements.md`

**Rules:**
- Read the `.docx` file first; extract all user stories verbatim.
- Ask clarifying questions before writing anything to `requirements.md`.
- Do not invent requirements the user has not confirmed.
- Show the complete `requirements.md` to the user before saving.
- **Gate:** User must confirm requirements are complete and accurate before Stage 2 begins.

---

## Stage 2 — Architecture Design

**Agent:** `Architecture Designer`  
**Trigger phrases:** "design architecture", "create architecture.md", "system design", "architecture based on requirements"  
**Input:** `output/requirements.md`  
**Output:** `output/architecture.md`

**Rules:**
- Read `output/requirements.md` fully before designing anything.
- Ask clarifying questions about constraints, infrastructure, and scale.
- Do not assume infrastructure choices without user confirmation.
- Present the full `architecture.md` to the user before finalizing.
- **Gate:** User must approve the architecture (or approve with conditions) before Stage 3 begins.

---

## Stage 3 — Design Review

**Agent:** `Design Review Analyst`  
**Trigger phrases:** "design review", "review architecture", "identify risks", "designreview.md", "risk assessment"  
**Input:** `output/architecture.md`  
**Output:** `output/designreview.md`

**Rules:**
- Read `output/architecture.md` fully before starting the review.
- Risk analysis is mandatory — do not skip it.
- Identify risks across all categories: security, scalability, data, operations, dependencies.
- Every HIGH-priority risk must have a documented mitigation.
- Do not approve a design without documented risk mitigation for each HIGH item.
- **Gate:** User must acknowledge the findings (APPROVED / APPROVED WITH CONDITIONS) before Stage 4 begins.

---

## Stage 4 — Implementation Planning

**Agent:** `Implementation Planner`  
**Trigger phrases:** "create implementation plan", "task breakdown", "sprint planning", "impl-plan.md", "dependency analysis"  
**Input:** `output/designreview.md`  
**Output:** `output/impl-plan.md`

**Rules:**
- Read `output/designreview.md` fully before planning.
- Convert every HIGH-priority risk finding into at least one TASK.
- Prioritize HIGH-risk mitigations in Sprint 1.
- Identify and document ALL task dependencies before ordering sprints.
- Always present the complete impl-plan.md to the user before finalizing.
- **Gate:** User must confirm the sprint plan and task breakdown before Stage 5 begins.

---

## Stage 5 — Implementation Execution

**Agent:** `Implementation Executor`  
**Trigger phrases:** "implement plan", "execute implementation tasks", "implement Batch A", "implement TASK-xxx"  
**Input:** `output/impl-plan.md`  
**Output:** Modified source files + `output/impl-code.md` (execution summary)

**Rules:**
- Read `output/impl-plan.md` fully before writing any code.
- Generate `output/impl-code.md` showing the planned code changes first.
- **Do not modify any application file before the user explicitly approves the batch.**
- Implement in small batches (Batch A first, then Batch B after Batch A is reviewed).
- After each batch: run `python -m py_compile` on all modified `.py` files.
- Document every file created or modified in `output/impl-code.md`.
- **Gate:** User must approve each batch individually before implementation begins. Never implement unapproved batches.

---

## Stage 6 — Code Review

**Agent:** `Code Review Peer`  
**Trigger phrases:** "code review", "review implementation", "generate review-code.md", "peer review", "pre-PR review"  
**Input:** Modified source files + `output/impl-code.md`  
**Output:** `output/review-code.md`

**Rules:**
- Evaluate every task batch against the 7-point checklist: Correctness, Security, Error Handling, Test Coverage, Clarity, DRY, Dependency Safety.
- Every finding must include: exact `file:line` reference, specific issue, actionable fix, severity (blocker/improvement).
- Assign a merge-ready score (1–10): 7+ = approved, 5–6 = approved with fixes, <5 = blocked.
- A score <5 or any blocker must prevent Stage 7 from starting.
- Do not approve code that exposes secrets, uses unparameterized SQL, or omits input validation.
- **Gate:** User must see the score and blocker list. If score < 7, blockers must be resolved and re-reviewed before Stage 7.

---

## Stage 7 — Code Verification

**Agent:** `Code Verification`  
**Trigger phrases:** "verify implementation", "run verification suite", "generate verifycode.md", "pre-merge verification"  
**Input:** `output/review-code.md` + modified source files  
**Output:** `output/verifycode.md`

**Rules:**
- Check that `output/review-code.md` is complete (all 7 sections present, no blank fields).
- Run `python -m py_compile` on every modified `.py` file.
- Run `pytest tests/` and capture pass/fail counts.
- Verify all imports resolve without errors.
- Confirm all files listed in `output/review-code.md` exist in the repository.
- Overall status must be PASS before Stage 8 can begin.
- **Gate:** `output/verifycode.md` must show overall status **PASS**. Any FAIL or BLOCKED status halts the pipeline; return to Stage 6.

---

## Stage 8 — Pull Request

**Agent:** `Pull Request Agent`  
**Trigger phrases:** "create pull request", "generate PR description", "prepare for merge", "open pull request"  
**Input:** `output/verifycode.md` (must be PASS) + `output/review-code.md`  
**Output:** `.github/pr-description.md` + updated `CHANGELOG.md` + draft PR

**Rules:**
- Read `output/verifycode.md` first. If status is not PASS, stop and report the blockers.
- The PR description must include all five sections: Summary, Changes Made, Test Evidence, Known Limitations, Reviewer Checklist.
- Update `CHANGELOG.md` following the Keep a Changelog format.
- Create the feature branch and open the PR in **draft** mode only.
- **Do not mark the PR ready for review or merge without explicit user approval.**
- **Gate:** User must respond "Approve PR" to remove draft status. Any other response halts the merge.

---

## Global Rules (Apply to All Stages)

1. **Never skip a stage.** Each stage output is the required input for the next stage.
2. **Never advance past a gate without explicit user confirmation.** "ok" counts as confirmation only when the previous stage output has been shown to the user.
3. **Never modify source code without batch-level approval from Stage 5.**
4. **All output documents go in `output/`.** Required files: `requirements.md`, `architecture.md`, `designreview.md`, `impl-plan.md`, `impl-code.md`, `review-code.md`, `verifycode.md`.
5. **Security is non-negotiable.** No secrets in source code, no unparameterized SQL, no disabled input validation — ever.
6. **If a blocker is found at any stage, stop and return to the previous stage.** Do not continue the pipeline with unresolved blockers.
7. **One batch at a time.** Never implement Batch B until Batch A has been reviewed (Stage 6) and verified (Stage 7).
8. **Do not add unrequested features, refactors, or improvements.** Only implement what is explicitly approved.

---

## Agent Trigger Quick Reference

| Say this...                          | Invokes...                  | Stage |
|--------------------------------------|-----------------------------|-------|
| "read user story" / "requirements.md" | Requirements Analyst        | 1     |
| "design architecture"                 | Architecture Designer       | 2     |
| "design review" / "identify risks"    | Design Review Analyst       | 3     |
| "create implementation plan"          | Implementation Planner      | 4     |
| "implement Batch A" / "implement plan"| Implementation Executor     | 5     |
| "code review" / "peer review"         | Code Review Peer            | 6     |
| "verify implementation"               | Code Verification           | 7     |
| "create pull request"                 | Pull Request Agent          | 8     |

---

## Document Dependency Map

```
Requirement Story/*.docx
        ↓
output/requirements.md          ← Stage 1 output / Stage 2 input
        ↓
output/architecture.md          ← Stage 2 output / Stage 3 input
        ↓
output/designreview.md          ← Stage 3 output / Stage 4 input
        ↓
output/impl-plan.md             ← Stage 4 output / Stage 5 input
        ↓
source files + output/impl-code.md   ← Stage 5 output / Stage 6 input
        ↓
output/review-code.md           ← Stage 6 output / Stage 7 input
        ↓
output/verifycode.md            ← Stage 7 output / Stage 8 input
        ↓
.github/pr-description.md
CHANGELOG.md
Draft PR on GitHub              ← Stage 8 output / Human merge decision
```
