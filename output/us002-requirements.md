# Requirements — US-002: Administrator Views and Searches Student Records

Story ID: US-002
Version: 1.0 | Date: 2026-06-24 | Sprint: 2

## User Story (Verbatim)
As a system administrator, I want to view a complete list of all registered
students and search/filter by name, email, or course, so that I can quickly
locate a specific student's record and take action (edit or delete) without
scrolling through hundreds of entries.

## Functional Requirements

FR-001  The system shall display a table on the All Students page listing every
        registered student with columns: ID, Name, Email, Course, Date of Birth,
        Enrolled, Phone, and Actions.

FR-002  The system shall provide a search box and a Search button on the All
        Students page. Search is triggered only on button click.

FR-003  Search shall query all columns: first_name, last_name, email, course,
        phone, and date_of_birth. Matching is case-insensitive and partial
        (LIKE %term%).

FR-004  When the search box is cleared and Search is clicked, the system shall
        display all registered students (full list restored).

FR-005  When no students match the search term, the table shall be empty and
        the message 'No students match your search.' shall be displayed.

FR-006  The Actions column shall provide a 'View / Edit' link navigating to the
        student detail page where fields can be updated.

FR-007  The Actions column shall provide a 'Delete' button. Clicking it must
        trigger a browser confirm() dialog. On confirmation, the student record
        is permanently deleted and a flash confirmation message is shown.

## Non-Functional Requirements

NFR-001  Search queries must use parameterized SQL (no string concatenation).
NFR-002  The All Students page is open to any user; authentication is out of
         scope for this sprint.
NFR-003  Pagination is out of scope for this sprint.
NFR-004  Table display order is unspecified; default database insertion order
         is acceptable.

## Acceptance Criteria (from Word document, verbatim)

AC-001  Given I navigate to the 'All Students' page, then I see a table listing
        every registered student with columns: ID, Name, Email, Course,
        Date of Birth, Enrolled, Phone, and Actions.

AC-002  Given I type a partial name (e.g., 'John') in the search box and click
        'Search', then only students whose first name, last name, email, or
        course contains 'John' are displayed.

AC-003  Given no students match the search term, then the table is empty and a
        message 'No students match your search.' is shown.

AC-004  Given I click 'View / Edit' on a student row, then I am taken to that
        student's detail page where I can update their information.

AC-005  Given I click 'Delete' on a student row and confirm the prompt, then
        the student is permanently removed and a confirmation flash message
        is shown.

## Clarifications Agreed (2026-06-24)

- Search columns: all columns (first_name, last_name, email, course, phone,
  date_of_birth)
- Search trigger: button click only (not live/on-type)
- Empty search: restores full student list
- Sort order: not specified; default insertion order acceptable
- Delete confirmation: browser confirm() dialog (existing main.js function)
- Authentication: deferred; page is open to anyone this sprint
- No-results message: exact wording — 'No students match your search.'

## Out of Scope (This Sprint)
- Pagination
- Authentication / login
- Column-based sorting
- Export to CSV/PDF
