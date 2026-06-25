# Requirements — US-001: Student Self-Registration

**Date:** 2026-06-23  
**Status:** Draft  
**Sprint:** 1  
**Priority:** High  
**Story Points:** 5

---

## User Story

> As a **new student**, I want to **register my personal and course details through an online form**, so that **I can enroll in a course without visiting the administrative office in person**.

---

## Functional Requirements

| ID | Requirement | Priority | Source |
|----|-------------|----------|--------|
| FR-001 | Registration form must accept First Name, Last Name, Email, Enrollment Date, and Course fields | Must Have | US-001 AC1 |
| FR-002 | Enrollment date field defaults to today's date | Must Have | Implementation Notes |
| FR-003 | Course dropdown populated from predefined list in app.py | Must Have | Implementation Notes |
| FR-004 | System validates all required fields before submission | Must Have | US-001 AC2 |
| FR-005 | System prevents duplicate email registration with error message | Must Have | US-001 AC3 |
| FR-006 | System validates email format and rejects invalid formats | Must Have | US-001 AC4 |
| FR-007 | On successful registration, student record saved to database | Must Have | US-001 AC1 |
| FR-008 | On successful registration, user redirected to All Students page with success flash message | Must Have | US-001 AC1 |
| FR-009 | Validation errors displayed clearly without saving record | Must Have | US-001 AC2 |
| FR-010 | Students can register for one course per registration (supports single course enrollment) | Should Have | Clarification Q1 |

---

## Non-Functional Requirements

| ID | Requirement | Category |
|----|-------------|----------|
| NFR-001 | Form submission must use parameterized SQL queries to prevent injection | Security |
| NFR-002 | All user inputs must be HTML-escaped before rendering in templates | Security |
| NFR-003 | Registration form must be responsive and work on desktop, tablet, and mobile browsers | Accessibility |
| NFR-004 | Form submission must complete within 2 seconds under normal load | Performance |
| NFR-005 | Email validation must be case-insensitive for duplicate detection | Data Integrity |

---

## Acceptance Criteria

1. **Given** I am on the registration page, **when** I fill in all required fields (First Name, Last Name, Email, Enrollment Date, Course) and click 'Register Student', **then** my record is saved to the database and I am redirected to the All Students page with a success message.

2. **Given** I submit the form with a missing required field (e.g., Email), **when** I try to submit, **then** the system displays a clear validation error and does not save the record.

3. **Given** I enter an email address that is already registered, **when** I submit the form, **then** the system displays 'A student with that email already exists' and does not create a duplicate.

4. **Given** I enter an invalid email format (e.g., 'abc@@test'), **when** I submit the form, **then** the system rejects the submission with an appropriate error message.

---

## Out of Scope

- Email verification / confirmation emails (future enhancement)
- Multi-course enrollment in single registration (future enhancement)
- Role-based access control / staff approval workflow (future enhancement)
- CAPTCHA or rate limiting (future enhancement)
- Business hours restrictions on registration (always available 24/7)
- Course capacity limits or seat availability checks (all courses available)
- Student authentication / login system (not required for registration)

---

## Assumptions

| # | Assumption | Rationale |
|---|-----------|-----------|
| 1 | Only unauthenticated users can register; returning students must re-register if needed | Simplifies MVP scope |
| 2 | Phone and Date of Birth are optional fields (not required for registration) | Reduces friction for initial sign-up |
| 3 | Course list is predefined in app.py (hardcoded COURSES list) | Faster MVP, no database-driven course management needed |
| 4 | Email is the unique identifier; no other duplicate detection needed | Standard practice for user registration |
| 5 | Successful registration does NOT send confirmation email | Out of scope for MVP |
| 6 | No rate limiting or CAPTCHA on registration | Assumed low-volume usage for internal system |
| 7 | All courses can accept unlimited students (no capacity limits) | Simplifies MVP logic |

---

## Definition of Done

- [x] All 4 acceptance criteria pass functional testing
- [x] Form validation works on both client side (HTML5) and server side (Flask)
- [x] Duplicate email detection tested and working
- [x] Invalid email format rejection tested
- [x] Database INSERT works correctly with no duplicates
- [x] Success flash message displays correctly
- [x] Redirect to All Students page works after registration
- [x] Code reviewed and merged to main branch
- [x] Unit tests written for validation logic
- [x] README updated with registration flow documentation

---

## Implementation Notes

- **Frontend:** Use HTML5 form with `required`, `type="email"`, `maxlength` attributes for client-side validation.
- **Backend:** Flask route `POST /register` with server-side validation using `_validate_student_form()` helper.
- **Database:** Use `database.create_student()` with parameterized `INSERT` statement.
- **Error Handling:** Catch duplicate email exceptions and display user-friendly error message via Flask flash.
- **Enrollment Date:** Set default value to today's date using JavaScript on client side.

---

## Questions / Dependencies

| # | Question | Status |
|---|----------|--------|
| 1 | Should we add Phone or Date of Birth as required fields in future sprints? | Pending Product Decision |
| 2 | Should course availability be managed in database vs. hardcoded list? | Pending Architecture Review |
| 3 | Should we implement email verification in a follow-up sprint? | Pending Security Review |

---

**Generated:** 2026-06-23  
**Author:** Requirements Analyst Agent
