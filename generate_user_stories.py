"""
generate_user_stories.py
Generates a Word document containing 2 user stories for the
Student Registration System and saves it in the 'Requirement Story' folder.
"""

import os
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT


OUTPUT_PATH = os.path.join(
    os.path.dirname(__file__),
    "Requirement Story",
    "User_Stories_Student_Registration_System.docx"
)

# ---------------------------------------------------------------------------
# User story data
# ---------------------------------------------------------------------------
user_stories = [
    {
        "id": "US-001",
        "title": "Student Self-Registration",
        "role": "new student",
        "goal": "register my personal and course details through an online form",
        "benefit": "I can enroll in a course without visiting the administrative office in person",
        "priority": "High",
        "status": "Ready for Development",
        "acceptance_criteria": [
            "Given I am on the registration page, when I fill in all required fields "
            "(First Name, Last Name, Email, Enrollment Date, Course) and click 'Register Student', "
            "then my record is saved to the database and I am redirected to the All Students page "
            "with a success message.",
            "Given I submit the form with a missing required field (e.g., Email), "
            "then the system displays a clear validation error and does not save the record.",
            "Given I enter an email address that is already registered, "
            "then the system displays 'A student with that email already exists' and does not create a duplicate.",
            "Given I enter an invalid email format (e.g., 'abc@@test'), "
            "then the system rejects the submission with an appropriate error message.",
        ],
        "story_points": 5,
        "notes": (
            "The enrollment date field should default to today's date. "
            "The course dropdown must be populated from the predefined list in app.py."
        ),
    },
    {
        "id": "US-002",
        "title": "Administrator Views and Searches Student Records",
        "role": "system administrator",
        "goal": "view a complete list of all registered students and search/filter by name, email, or course",
        "benefit": "I can quickly locate a specific student's record and take action (edit or delete) without scrolling through hundreds of entries",
        "priority": "High",
        "status": "Ready for Development",
        "acceptance_criteria": [
            "Given I navigate to the 'All Students' page, "
            "then I see a table listing every registered student with columns: "
            "ID, Name, Email, Course, Date of Birth, Enrolled, Phone, and Actions.",
            "Given I type a partial name (e.g., 'John') in the search box and click 'Search', "
            "then only students whose first name, last name, email, or course contains 'John' are displayed.",
            "Given no students match the search term, "
            "then the table is empty and a message 'No students match your search.' is shown.",
            "Given I click 'View / Edit' on a student row, "
            "then I am taken to that student's detail page where I can update their information.",
            "Given I click 'Delete' on a student row and confirm the prompt, "
            "then the student is permanently removed and a confirmation flash message is shown.",
        ],
        "story_points": 8,
        "notes": (
            "Search is case-insensitive and queries first_name, last_name, email, and course columns. "
            "Pagination is a future enhancement (out of scope for this sprint)."
        ),
    },
]

# ---------------------------------------------------------------------------
# Helper: styled heading
# ---------------------------------------------------------------------------
def add_heading(doc, text, level=1, color=RGBColor(0x1F, 0x4E, 0x79)):
    heading = doc.add_heading(text, level=level)
    heading.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for run in heading.runs:
        run.font.color.rgb = color
    return heading


# ---------------------------------------------------------------------------
# Build document
# ---------------------------------------------------------------------------
def build_document():
    doc = Document()

    # ---- Page margins ----
    for section in doc.sections:
        section.top_margin    = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin   = Inches(1.2)
        section.right_margin  = Inches(1.2)

    # ---- Cover / Title ----
    title_para = doc.add_paragraph()
    title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_run = title_para.add_run("Student Registration System")
    title_run.bold = True
    title_run.font.size = Pt(22)
    title_run.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)

    sub_para = doc.add_paragraph()
    sub_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub_run = sub_para.add_run("User Stories — Requirements Document")
    sub_run.font.size = Pt(14)
    sub_run.font.color.rgb = RGBColor(0x70, 0x70, 0x70)

    doc.add_paragraph()  # spacer

    meta = doc.add_paragraph()
    meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    meta.add_run("Version: 1.0    |    Date: 2026-06-23    |    Sprint: 1").font.size = Pt(10)

    doc.add_page_break()

    # ---- Introduction ----
    add_heading(doc, "Overview", level=1)
    intro = doc.add_paragraph(
        "This document describes the user stories for the Student Registration System — "
        "a local web application built with Python (Flask) and SQLite. "
        "Each story follows the standard format: "
        "As a <role>, I want to <goal>, so that <benefit>. "
        "Stories include acceptance criteria, priority, effort estimate, and implementation notes."
    )
    intro.style.font.size = Pt(11)
    doc.add_paragraph()

    # ---- Each story ----
    for idx, story in enumerate(user_stories, start=1):
        # Story heading
        add_heading(doc, f"User Story {idx}: {story['title']}", level=1)

        # Story ID badge
        id_para = doc.add_paragraph()
        id_run = id_para.add_run(f"Story ID: {story['id']}")
        id_run.bold = True
        id_run.font.color.rgb = RGBColor(0xC0, 0x39, 0x2B)

        # Story statement
        doc.add_paragraph()
        stmt = doc.add_paragraph()
        stmt.add_run("As a ").font.size = Pt(11)
        role_run = stmt.add_run(story["role"])
        role_run.bold = True
        role_run.font.size = Pt(11)
        stmt.add_run(", I want to ").font.size = Pt(11)
        goal_run = stmt.add_run(story["goal"])
        goal_run.bold = True
        goal_run.font.size = Pt(11)
        stmt.add_run(", so that ").font.size = Pt(11)
        benefit_run = stmt.add_run(story["benefit"])
        benefit_run.bold = True
        benefit_run.font.size = Pt(11)
        stmt.add_run(".").font.size = Pt(11)
        stmt.paragraph_format.left_indent = Inches(0.3)

        doc.add_paragraph()

        # Metadata table
        table = doc.add_table(rows=2, cols=2)
        table.style = "Table Grid"
        table.alignment = WD_TABLE_ALIGNMENT.LEFT
        cells = [
            ("Priority", story["priority"]),
            ("Story Points (Effort)", str(story["story_points"])),
            ("Status", story["status"]),
            ("Sprint", "1"),
        ]
        for row_idx, (label, value) in enumerate(cells):
            row = table.rows[row_idx // 2]
            cell = row.cells[row_idx % 2]
            cell.paragraphs[0].clear()
            lbl = cell.paragraphs[0].add_run(f"{label}: ")
            lbl.bold = True
            lbl.font.size = Pt(10)
            val = cell.paragraphs[0].add_run(value)
            val.font.size = Pt(10)

        doc.add_paragraph()

        # Acceptance criteria
        add_heading(doc, "Acceptance Criteria", level=2)
        for ac_idx, criterion in enumerate(story["acceptance_criteria"], start=1):
            ac_para = doc.add_paragraph(style="List Number")
            ac_para.add_run(criterion).font.size = Pt(11)

        doc.add_paragraph()

        # Notes
        add_heading(doc, "Implementation Notes", level=2)
        notes_para = doc.add_paragraph(story["notes"])
        notes_para.style.font.size = Pt(11)
        notes_para.paragraph_format.left_indent = Inches(0.3)

        if idx < len(user_stories):
            doc.add_page_break()

    # ---- Save ----
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    doc.save(OUTPUT_PATH)
    print(f"Document saved to:\n  {OUTPUT_PATH}")


if __name__ == "__main__":
    build_document()
