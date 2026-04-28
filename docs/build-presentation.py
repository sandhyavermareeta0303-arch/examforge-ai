"""Build the ExamForge AI final-year project presentation as a fully editable .pptx.

Diagrams (architecture, data flow, RBAC matrix) are drawn with native
PowerPoint shapes so the student can edit colors, text, and connectors.
Screenshots are embedded as movable images.

Run:
    python docs/build-presentation.py
Output:
    docs/ExamForge-AI-Project-Presentation.pptx
"""
from __future__ import annotations

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt, Emu


# ---------------------------------------------------------------------------
# Styling
# ---------------------------------------------------------------------------

DOCS_DIR = Path(__file__).resolve().parent
SCREENS = DOCS_DIR / "screenshots"
OUTPUT = DOCS_DIR / "ExamForge-AI-Project-Presentation.pptx"

CREAM = RGBColor(0xF6, 0xF1, 0xE8)
SURFACE = RGBColor(0xFF, 0xFA, 0xF2)
INK = RGBColor(0x1F, 0x1D, 0x1A)
ACCENT = RGBColor(0xB5, 0x49, 0x2D)
ACCENT_DARK = RGBColor(0x7E, 0x2F, 0x1A)
LINE = RGBColor(0xE0, 0xD7, 0xC7)
MUTED = RGBColor(0x7A, 0x6E, 0x5E)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

ROLE_COLORS = {
    "admin": RGBColor(0xB5, 0x49, 0x2D),
    "teacher": RGBColor(0x1A, 0x44, 0x80),
    "student": RGBColor(0x1D, 0x6B, 0x3A),
    "staff": RGBColor(0x5A, 0x1A, 0x80),
}

SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)


prs = Presentation()
prs.slide_width = SLIDE_WIDTH
prs.slide_height = SLIDE_HEIGHT

BLANK_LAYOUT = prs.slide_layouts[6]  # blank


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def add_blank_slide():
    return prs.slides.add_slide(BLANK_LAYOUT)


def fill_background(slide, color: RGBColor) -> None:
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_WIDTH, SLIDE_HEIGHT)
    bg.fill.solid()
    bg.fill.fore_color.rgb = color
    bg.line.fill.background()
    bg.shadow.inherit = False
    return bg


def add_text(
    slide,
    left,
    top,
    width,
    height,
    text: str,
    *,
    size: int = 18,
    bold: bool = False,
    italic: bool = False,
    color: RGBColor = INK,
    align=PP_ALIGN.LEFT,
    font_name: str = "Calibri",
):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    run.font.name = font_name
    return box


def add_bulleted_text(
    slide,
    left,
    top,
    width,
    height,
    bullets: list[str],
    *,
    size: int = 16,
    color: RGBColor = INK,
    bullet_color: RGBColor | None = None,
    line_spacing: float = 1.2,
):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    for i, bullet in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.line_spacing = line_spacing
        marker = p.add_run()
        marker.text = "▸  "
        marker.font.size = Pt(size)
        marker.font.bold = True
        marker.font.color.rgb = bullet_color or ACCENT
        marker.font.name = "Calibri"
        body = p.add_run()
        body.text = bullet
        body.font.size = Pt(size)
        body.font.color.rgb = color
        body.font.name = "Calibri"
    return box


def add_rect(slide, left, top, width, height, *, fill: RGBColor, line_color: RGBColor | None = None, rounded: bool = True):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE,
        left,
        top,
        width,
        height,
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    if line_color is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line_color
        shape.line.width = Pt(0.75)
    shape.shadow.inherit = False
    return shape


def add_box_with_text(slide, left, top, width, height, label: str, *, fill: RGBColor, text_color: RGBColor = WHITE, size: int = 14, bold: bool = True):
    add_rect(slide, left, top, width, height, fill=fill)
    box = add_text(
        slide,
        left,
        top,
        width,
        height,
        label,
        size=size,
        bold=bold,
        color=text_color,
        align=PP_ALIGN.CENTER,
    )
    box.text_frame.vertical_anchor = 3  # middle
    return box


def add_arrow(slide, x1, y1, x2, y2, *, color: RGBColor = ACCENT, weight: float = 1.5):
    line = slide.shapes.add_connector(2, x1, y1, x2, y2)  # straight connector
    line.line.color.rgb = color
    line.line.width = Pt(weight)
    line.line.end_arrow_type = 2  # arrow
    return line


def add_header_band(slide, title: str, subtitle: str | None = None):
    fill_background(slide, CREAM)
    band = add_rect(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(0.6), fill=ACCENT_DARK, rounded=False)
    add_text(
        slide,
        Inches(0.4),
        Inches(0.05),
        SLIDE_WIDTH - Inches(0.8),
        Inches(0.5),
        "ExamForge AI  •  MCA Final Year Project",
        size=12,
        color=WHITE,
        bold=True,
    )
    add_text(
        slide,
        Inches(0.5),
        Inches(0.8),
        SLIDE_WIDTH - Inches(1.0),
        Inches(0.7),
        title,
        size=30,
        bold=True,
        color=ACCENT_DARK,
    )
    if subtitle:
        add_text(
            slide,
            Inches(0.5),
            Inches(1.45),
            SLIDE_WIDTH - Inches(1.0),
            Inches(0.5),
            subtitle,
            size=14,
            italic=True,
            color=MUTED,
        )


def add_footer(slide, page_num: int, total: int):
    add_text(
        slide,
        Inches(0.5),
        SLIDE_HEIGHT - Inches(0.4),
        Inches(8),
        Inches(0.3),
        "ExamForge AI — RBAC-enabled retrieval-grounded paper generator",
        size=9,
        color=MUTED,
    )
    add_text(
        slide,
        SLIDE_WIDTH - Inches(2.5),
        SLIDE_HEIGHT - Inches(0.4),
        Inches(2),
        Inches(0.3),
        f"Slide {page_num} / {total}",
        size=9,
        color=MUTED,
        align=PP_ALIGN.RIGHT,
    )


# ---------------------------------------------------------------------------
# Slide builders
# ---------------------------------------------------------------------------

def slide_cover():
    s = add_blank_slide()
    fill_background(s, CREAM)
    # Side accent
    add_rect(s, Inches(0), Inches(0), Inches(0.5), SLIDE_HEIGHT, fill=ACCENT, rounded=False)
    add_rect(s, Inches(0.5), Inches(0), Inches(0.1), SLIDE_HEIGHT, fill=ACCENT_DARK, rounded=False)

    add_text(s, Inches(1.0), Inches(0.6), Inches(11), Inches(0.4),
             "MCA — FINAL YEAR PROJECT", size=12, bold=True, color=ACCENT_DARK)

    add_text(s, Inches(1.0), Inches(1.2), Inches(11), Inches(1.2),
             "ExamForge AI", size=64, bold=True, color=ACCENT_DARK)

    add_text(s, Inches(1.0), Inches(2.5), Inches(11), Inches(0.7),
             "Retrieval-Grounded Question & Sample-Paper Generator",
             size=24, italic=True, color=INK)

    add_text(s, Inches(1.0), Inches(3.2), Inches(11), Inches(0.5),
             "with Role-Based Access Control (Admin · Teacher · Student · Staff)",
             size=18, color=MUTED)

    # Student card
    card = add_rect(s, Inches(1.0), Inches(4.3), Inches(11.2), Inches(2.2),
                    fill=SURFACE, line_color=LINE)

    add_text(s, Inches(1.4), Inches(4.5), Inches(5), Inches(0.3),
             "SUBMITTED BY", size=10, bold=True, color=MUTED)
    add_text(s, Inches(1.4), Inches(4.8), Inches(5), Inches(0.5),
             "[Your Name]", size=22, bold=True, color=INK)
    add_text(s, Inches(1.4), Inches(5.3), Inches(5), Inches(0.4),
             "Roll No: [Your Roll Number]", size=14, color=MUTED)
    add_text(s, Inches(1.4), Inches(5.6), Inches(5), Inches(0.4),
             "Master of Computer Applications (MCA)", size=14, color=MUTED)
    add_text(s, Inches(1.4), Inches(5.9), Inches(5), Inches(0.4),
             "KIT, affiliated to AKTU Lucknow", size=14, color=MUTED)

    add_text(s, Inches(7.4), Inches(4.5), Inches(5), Inches(0.3),
             "UNDER THE SUPERVISION OF", size=10, bold=True, color=MUTED)
    add_text(s, Inches(7.4), Inches(4.8), Inches(5), Inches(0.5),
             "[Supervisor's Name]", size=22, bold=True, color=INK)
    add_text(s, Inches(7.4), Inches(5.3), Inches(5), Inches(0.4),
             "Department of Computer Applications", size=14, color=MUTED)
    add_text(s, Inches(7.4), Inches(5.9), Inches(5), Inches(0.4),
             "Academic Year 2025-26", size=14, color=MUTED)

    add_text(s, Inches(1.0), Inches(6.8), Inches(11), Inches(0.4),
             "Submitted in partial fulfilment of the requirements for the Master of Computer Applications degree",
             size=11, italic=True, color=MUTED, align=PP_ALIGN.CENTER)


def slide_acknowledgement():
    s = add_blank_slide()
    add_header_band(s, "Acknowledgement", "Gratitude to the people who made this possible")
    text = (
        "I would like to express my sincere gratitude to my project supervisor, [Supervisor's Name], "
        "for the constant guidance, encouragement, and constructive feedback throughout this project.\n\n"
        "I am thankful to the Head of Department and the entire Department of Computer Applications at "
        "KIT (AKTU) for providing me with the academic environment and infrastructure to pursue this work.\n\n"
        "I also thank my classmates and family for their support during the development and testing phases. "
        "Finally, I am grateful to the open-source community whose tools — FastAPI, Next.js, SQLAlchemy, "
        "ReportLab — formed the foundation of this project."
    )
    add_text(s, Inches(0.7), Inches(1.9), Inches(12), Inches(5), text, size=16, color=INK)


def slide_abstract():
    s = add_blank_slide()
    add_header_band(s, "Abstract", "Project synopsis at a glance")
    text = (
        "ExamForge AI is a web-based platform that automates the generation of practice question banks, "
        "quizzes, and structured sample papers from academic source material. The system implements a "
        "retrieval-augmented generation (RAG) pipeline that grounds every question in the actual document "
        "corpus uploaded by faculty.\n\n"
        "A four-tier role-based access control (RBAC) layer governs every action: admins manage users and "
        "the platform, teachers maintain content and produce papers, students generate practice papers for "
        "revision, and staff handle ingestion of source documents. JSON Web Tokens enforce authentication "
        "and authorization across all API endpoints.\n\n"
        "The system has been tested end-to-end with five automated test suites covering authentication, "
        "permissions, paper generation, and PDF download — all 117 checks pass against the live deployment. "
        "An offline-safe fallback ensures the pipeline produces useful output even without an LLM key."
    )
    add_text(s, Inches(0.7), Inches(1.9), Inches(12), Inches(5.2), text, size=15, color=INK)


def slide_toc():
    s = add_blank_slide()
    add_header_band(s, "Table of Contents")
    items_left = [
        "Introduction",
        "Problem Statement",
        "Objectives",
        "Scope of the Project",
        "Existing System",
        "Proposed System",
        "Technology Stack",
        "System Architecture",
        "Component Diagram",
    ]
    items_right = [
        "RBAC Roles & Permissions",
        "Data Flow Diagram",
        "Database Schema",
        "Module Description",
        "Screenshots",
        "API Endpoints",
        "Testing & Validation",
        "Future Scope",
        "Conclusion",
    ]
    for i, item in enumerate(items_left):
        add_text(s, Inches(0.9), Inches(1.9 + i * 0.5), Inches(0.7), Inches(0.5),
                 f"{i+1:02d}", size=20, bold=True, color=ACCENT)
        add_text(s, Inches(1.6), Inches(1.95 + i * 0.5), Inches(4.5), Inches(0.5),
                 item, size=16, color=INK)
    for i, item in enumerate(items_right):
        add_text(s, Inches(7.0), Inches(1.9 + i * 0.5), Inches(0.7), Inches(0.5),
                 f"{i+10:02d}", size=20, bold=True, color=ACCENT)
        add_text(s, Inches(7.7), Inches(1.95 + i * 0.5), Inches(5.0), Inches(0.5),
                 item, size=16, color=INK)


def slide_introduction():
    s = add_blank_slide()
    add_header_band(s, "Introduction", "What ExamForge AI is, and why it exists")
    add_bulleted_text(s, Inches(0.7), Inches(1.9), Inches(12), Inches(5), [
        "Faculty in colleges and schools spend hours every term hand-crafting practice papers, "
        "quizzes, and revision question banks for their students.",
        "ExamForge AI automates this work by reading the same source notes a teacher uses, "
        "and producing structured sample papers (MCQ, short-answer, long-answer) on demand.",
        "Each generated question is grounded in retrieved source chunks — not invented — so the "
        "output stays faithful to the syllabus.",
        "Different stakeholders need different tools: admins manage the platform, teachers manage "
        "content, students practice, and staff feed the source library.",
        "ExamForge AI delivers all of this from a single web application with role-based access "
        "control, secure JWT authentication, and one-click PDF export.",
    ], size=15)


def slide_problem_statement():
    s = add_blank_slide()
    add_header_band(s, "Problem Statement", "The pain that this project removes")
    add_bulleted_text(s, Inches(0.7), Inches(1.9), Inches(12), Inches(5), [
        "Generating high-quality practice papers from textbook material is time-consuming, "
        "repetitive, and difficult to scale across many subjects.",
        "Free LLM tools generate ungrounded answers — they hallucinate facts that aren't in the "
        "actual course material, which is unacceptable for academic settings.",
        "Most existing tools either expose every feature to every user (no permission separation) or "
        "lock everything behind admin accounts, hurting day-to-day usability.",
        "Students need a fast, self-service way to generate revision papers; teachers need control "
        "over the source corpus; staff need a simple ingestion interface — but no single tool serves "
        "all three roles cleanly.",
        "There is a need for a unified, role-aware platform that combines document ingestion, "
        "retrieval-grounded question generation, and per-role workflows in one place.",
    ], size=15)


def slide_objectives():
    s = add_blank_slide()
    add_header_band(s, "Objectives", "What the project sets out to achieve")
    objectives = [
        ("Build a secure web platform", "FastAPI backend + Next.js frontend, JWT auth, PBKDF2 password hashing"),
        ("Implement four-tier RBAC", "admin, teacher, student, staff — each with distinct permissions and a tailored UI"),
        ("Ingest multi-format documents", "PDF, DOCX, TXT — chunked, embedded, and stored in a vector index"),
        ("Generate grounded papers", "Retrieval-augmented generation pipeline produces MCQ + short + long questions"),
        ("Provide editable per-role workspaces", "Distinct dashboards so each user only sees actions relevant to them"),
        ("Render downloadable PDFs", "ReportLab-based PDF builder with sectioned, exam-style output"),
        ("Deliver offline-safe fallback", "Templated generator runs even without an OpenAI key"),
        ("Validate with automated tests", "Five test suites: auth smoke, role journey, workflow, generation, frontend"),
    ]
    y = 1.9
    for title, desc in objectives:
        add_rect(s, Inches(0.7), Inches(y), Inches(0.18), Inches(0.5), fill=ACCENT)
        add_text(s, Inches(1.0), Inches(y - 0.02), Inches(11.5), Inches(0.35),
                 title, size=14, bold=True, color=INK)
        add_text(s, Inches(1.0), Inches(y + 0.25), Inches(11.5), Inches(0.3),
                 desc, size=11, color=MUTED)
        y += 0.6


def slide_scope():
    s = add_blank_slide()
    add_header_band(s, "Scope of the Project", "Boundaries of what is delivered")
    add_text(s, Inches(0.7), Inches(1.9), Inches(6), Inches(0.4),
             "IN SCOPE", size=14, bold=True, color=RGBColor(0x1D, 0x6B, 0x3A))
    add_bulleted_text(s, Inches(0.7), Inches(2.3), Inches(6), Inches(4), [
        "Web app for desktop browsers (Chrome, Edge, Firefox)",
        "User registration + login (admin-managed)",
        "Course / subject catalog with CRUD",
        "Document upload, scan, fetch (with OCR fallback)",
        "Embedding + retrieval pipeline (FAISS-backed)",
        "Question + paper generation with PDF export",
        "Role-based UI for four distinct user types",
        "Automated end-to-end test suites",
    ], size=14)
    add_text(s, Inches(7.0), Inches(1.9), Inches(6), Inches(0.4),
             "OUT OF SCOPE", size=14, bold=True, color=ACCENT_DARK)
    add_bulleted_text(s, Inches(7.0), Inches(2.3), Inches(6), Inches(4), [
        "Native mobile apps (Android / iOS)",
        "Offline desktop installer",
        "Built-in payment / subscription billing",
        "Real-time chat or collaboration features",
        "Auto-grading of student attempts",
        "Plagiarism detection on generated papers",
        "Multi-tenant institutional isolation (single tenant only)",
    ], size=14, bullet_color=MUTED)


def slide_existing_system():
    s = add_blank_slide()
    add_header_band(s, "Existing System", "What is currently used and where it falls short")
    add_bulleted_text(s, Inches(0.7), Inches(1.9), Inches(12), Inches(5), [
        "Manual paper drafting: faculty rewrite questions every term — slow, inconsistent, "
        "and error-prone.",
        "Generic LLM chat tools (ChatGPT, Gemini): generate questions but cannot ground them in "
        "the institution's specific syllabus or notes — leads to hallucinated content.",
        "Question-bank software (commercial): expensive, closed-source, often does not support "
        "role separation, and rarely allows on-prem retrieval.",
        "Learning management systems (Moodle, Canvas): focus on content delivery and grading, not "
        "on automated question generation from source material.",
        "Therefore: no readily available open solution combines retrieval-grounded generation, "
        "multi-role access, and self-service paper export — which is the gap ExamForge AI fills.",
    ], size=15)


def slide_proposed_system():
    s = add_blank_slide()
    add_header_band(s, "Proposed System", "How ExamForge AI solves the problem")
    add_bulleted_text(s, Inches(0.7), Inches(1.9), Inches(12), Inches(5), [
        "Single web application combining ingestion, retrieval, generation, and PDF export.",
        "Document chunks are embedded once and indexed in FAISS — every paper request retrieves "
        "the top-K most relevant chunks before any LLM call.",
        "Generation is gated by a templated fallback so it ALWAYS produces a usable paper — even if "
        "the LLM provider is unavailable.",
        "Four-role RBAC: admin, teacher, student, staff. Each role lands on a tailored workspace "
        "and only sees actions allowed by their role.",
        "Stateless JWT-based authentication: tokens carry the role, signed with HMAC-SHA256.",
        "Per-role API guards on the backend (HTTP 403) AND per-role UI gating on the frontend.",
        "Comprehensive automated test suites validate every role's flow end-to-end.",
    ], size=15)


def slide_tech_stack():
    s = add_blank_slide()
    add_header_band(s, "Technology Stack")
    columns = [
        ("BACKEND", ACCENT, [
            "Python 3.14",
            "FastAPI 0.115",
            "Uvicorn (ASGI)",
            "SQLAlchemy 2.0",
            "Pydantic v2",
            "PBKDF2-HMAC-SHA256",
            "JWT (HMAC-SHA256)",
            "ReportLab (PDF)",
        ]),
        ("RAG PIPELINE", RGBColor(0x1A, 0x44, 0x80), [
            "OpenAI / OpenAI-compatible API",
            "FAISS (vector index)",
            "PyMuPDF + pdfplumber (PDF)",
            "python-docx (DOCX)",
            "pytesseract (OCR fallback)",
            "BeautifulSoup + httpx (web fetch)",
            "Templated offline fallback",
        ]),
        ("FRONTEND", RGBColor(0x1D, 0x6B, 0x3A), [
            "Next.js 15.5 (App Router)",
            "React 19",
            "TypeScript 5.8",
            "React Context (auth state)",
            "fetch + Blob downloads",
            "CSS-in-globals (no UI lib)",
            "Playwright (UI capture)",
        ]),
        ("INFRASTRUCTURE", RGBColor(0x5A, 0x1A, 0x80), [
            "SQLite (dev) / PostgreSQL (prod)",
            "GitHub (source control)",
            "Optional: Ollama (local LLM)",
            "Optional: S3 (file storage)",
            "uvicorn --reload (dev)",
        ]),
    ]
    col_w = Inches(2.95)
    col_gap = Inches(0.15)
    start_left = Inches(0.55)
    for i, (title, color, items) in enumerate(columns):
        x = start_left + (col_w + col_gap) * i
        add_box_with_text(s, x, Inches(1.95), col_w, Inches(0.55), title, fill=color, size=14)
        add_rect(s, x, Inches(2.55), col_w, Inches(4.6), fill=SURFACE, line_color=LINE)
        for j, item in enumerate(items):
            add_text(s, x + Inches(0.18), Inches(2.7 + j * 0.45), col_w - Inches(0.3), Inches(0.4),
                     "•  " + item, size=12, color=INK)


def slide_architecture():
    s = add_blank_slide()
    add_header_band(s, "System Architecture", "High-level layered view")

    # 5 horizontal bands
    band_h = Inches(0.85)
    bands = [
        ("CLIENT LAYER",      Inches(1.7), [("Web Browser", 1, 4)]),
        ("PRESENTATION",      Inches(2.7), [("Next.js App (App Router)", 1, 4)]),
        ("API LAYER",         Inches(3.7), [("FastAPI Router (/api)", 1, 4)]),
        ("SERVICE LAYER",     Inches(4.7), [
            ("Auth + RBAC", 0.4, 0.85),
            ("Catalog", 1.4, 0.7),
            ("Documents (Upload/Scan/OCR)", 2.2, 1.5),
            ("Retrieval (FAISS)", 3.85, 0.95),
            ("Generation (LLM/Fallback)", 4.95, 1.15),
        ]),
        ("DATA LAYER",        Inches(5.7), [
            ("SQLite / PostgreSQL", 0.4, 1.5),
            ("FAISS Vector Index", 2.0, 1.25),
            ("File Storage (PDFs / Uploads)", 3.4, 1.85),
        ]),
    ]
    diagram_left = Inches(1.0)
    diagram_w = Inches(11.3)
    for label, top, items in bands:
        # band background
        add_rect(s, diagram_left, top, diagram_w, band_h, fill=SURFACE, line_color=LINE)
        add_text(s, diagram_left + Inches(0.2), top + Inches(0.05), Inches(2), Inches(0.3),
                 label, size=10, bold=True, color=ACCENT_DARK)
        # boxes inside band
        if len(items) == 1:
            text, _x, _w = items[0]
            add_box_with_text(
                s,
                diagram_left + Inches(2.4),
                top + Inches(0.25),
                diagram_w - Inches(2.6),
                Inches(0.5),
                text,
                fill=ACCENT_DARK if "Web" in text or "Next" in text else ACCENT,
                size=12,
            )
        else:
            for text, x_in, w_in in items:
                add_box_with_text(
                    s,
                    diagram_left + Inches(2.4) + Inches(x_in),
                    top + Inches(0.25),
                    Inches(w_in),
                    Inches(0.5),
                    text,
                    fill=ACCENT,
                    size=10,
                )
    # Arrows between bands (centered)
    arrow_x = diagram_left + diagram_w / 2
    arrow_pairs = [
        (Inches(1.7) + band_h, Inches(2.7)),
        (Inches(2.7) + band_h, Inches(3.7)),
        (Inches(3.7) + band_h, Inches(4.7)),
        (Inches(4.7) + band_h, Inches(5.7)),
    ]
    for y1, y2 in arrow_pairs:
        add_arrow(s, arrow_x, y1, arrow_x, y2, color=ACCENT_DARK, weight=2)

    add_text(s, Inches(0.7), Inches(6.7), Inches(12), Inches(0.4),
             "Each layer is independent and replaceable: swap SQLite for Postgres, or swap the LLM provider — no other layer changes.",
             size=11, italic=True, color=MUTED, align=PP_ALIGN.CENTER)


def slide_component_diagram():
    s = add_blank_slide()
    add_header_band(s, "Component Diagram", "Major modules and how they connect")

    # User block
    add_box_with_text(s, Inches(0.7), Inches(2.0), Inches(2.0), Inches(0.7),
                      "User\n(browser)", fill=INK, size=12)

    # Frontend modules
    add_rect(s, Inches(3.0), Inches(1.7), Inches(3.5), Inches(2.4), fill=SURFACE, line_color=ACCENT)
    add_text(s, Inches(3.1), Inches(1.75), Inches(3), Inches(0.3),
             "FRONTEND (Next.js)", size=10, bold=True, color=ACCENT_DARK)
    fe_items = ["Auth Context", "Route Guard", "Role Workspaces", "API Client (fetch + Bearer)"]
    for i, item in enumerate(fe_items):
        add_box_with_text(s, Inches(3.15), Inches(2.05 + i * 0.5), Inches(3.2), Inches(0.4),
                          item, fill=ACCENT, size=11)

    # Backend modules
    add_rect(s, Inches(7.0), Inches(1.7), Inches(5.6), Inches(4.3), fill=SURFACE, line_color=ACCENT_DARK)
    add_text(s, Inches(7.1), Inches(1.75), Inches(3), Inches(0.3),
             "BACKEND (FastAPI)", size=10, bold=True, color=ACCENT_DARK)
    be_items = [
        ("/api/auth   — JWT login + user CRUD", ACCENT),
        ("/api/courses, /api/subjects", ACCENT),
        ("/api/documents — upload / scan / fetch", ACCENT),
        ("/api/generate-paper — RAG pipeline", ACCENT),
        ("/api/generated-papers — list + download", ACCENT),
        ("Auth Service (PBKDF2 + JWT)", ACCENT_DARK),
        ("Retrieval Service (FAISS top-K)", ACCENT_DARK),
        ("Generation Service (LLM + fallback)", ACCENT_DARK),
    ]
    for i, (item, color) in enumerate(be_items):
        add_box_with_text(s, Inches(7.15), Inches(2.05 + i * 0.45), Inches(5.3), Inches(0.4),
                          item, fill=color, size=11)

    # Data stores
    add_rect(s, Inches(0.7), Inches(5.0), Inches(6.0), Inches(1.8), fill=SURFACE, line_color=LINE)
    add_text(s, Inches(0.85), Inches(5.05), Inches(3), Inches(0.3),
             "DATA STORES", size=10, bold=True, color=MUTED)
    add_box_with_text(s, Inches(0.85), Inches(5.4), Inches(1.7), Inches(1.3),
                      "Relational DB\n(users, courses,\ndocuments, papers)", fill=INK, size=10)
    add_box_with_text(s, Inches(2.65), Inches(5.4), Inches(1.7), Inches(1.3),
                      "FAISS Vector\nIndex\n(chunks)", fill=INK, size=10)
    add_box_with_text(s, Inches(4.45), Inches(5.4), Inches(2.1), Inches(1.3),
                      "File Storage\n(uploaded PDFs,\ngenerated PDFs)", fill=INK, size=10)

    # Connectors
    add_arrow(s, Inches(2.7), Inches(2.35), Inches(3.0), Inches(2.35), weight=2)
    add_arrow(s, Inches(6.5), Inches(2.85), Inches(7.0), Inches(2.85), weight=2)
    add_arrow(s, Inches(9.8), Inches(6.0), Inches(6.7), Inches(6.0), weight=2, color=MUTED)


def slide_rbac_matrix():
    s = add_blank_slide()
    add_header_band(s, "RBAC — Roles & Permissions Matrix")
    columns = ["Action", "Admin", "Teacher", "Student", "Staff"]
    rows = [
        ("Login / view own profile",        True, True, True, True),
        ("Browse public catalog",           True, True, True, True),
        ("Generate sample paper",           True, True, True, False),
        ("Download generated paper",        True, True, True, True),
        ("Upload / scan / fetch documents", True, True, False, True),
        ("Create course",                   True, True, False, False),
        ("Add subject",                     True, True, False, True),
        ("List all users",                  True, False, False, False),
        ("Create / update / delete user",   True, False, False, False),
        ("View admin dashboard",            True, False, False, False),
    ]

    diagram_top = Inches(1.95)
    diagram_left = Inches(0.7)
    col_widths = [Inches(5.5), Inches(1.6), Inches(1.6), Inches(1.6), Inches(1.6)]
    row_h = Inches(0.4)

    # Header
    x = diagram_left
    for i, label in enumerate(columns):
        color = ACCENT_DARK if i == 0 else (
            ROLE_COLORS["admin"] if label.lower() == "admin" else
            ROLE_COLORS["teacher"] if label.lower() == "teacher" else
            ROLE_COLORS["student"] if label.lower() == "student" else
            ROLE_COLORS["staff"]
        )
        add_box_with_text(s, x, diagram_top, col_widths[i], row_h, label, fill=color, size=12)
        x += col_widths[i]

    # Rows
    for r, (action, *perms) in enumerate(rows):
        y = diagram_top + row_h * (r + 1)
        x = diagram_left
        # action cell
        add_rect(s, x, y, col_widths[0], row_h,
                 fill=SURFACE if r % 2 == 0 else CREAM, line_color=LINE)
        add_text(s, x + Inches(0.15), y + Inches(0.05), col_widths[0] - Inches(0.2), row_h - Inches(0.05),
                 action, size=11, color=INK)
        x += col_widths[0]
        for i, allowed in enumerate(perms):
            add_rect(s, x, y, col_widths[i + 1], row_h,
                     fill=SURFACE if r % 2 == 0 else CREAM, line_color=LINE)
            mark = "✓" if allowed else "✗"
            color = RGBColor(0x1D, 0x6B, 0x3A) if allowed else ACCENT_DARK
            add_text(s, x, y + Inches(0.04), col_widths[i + 1], row_h,
                     mark, size=14, bold=True, color=color, align=PP_ALIGN.CENTER)
            x += col_widths[i + 1]

    add_text(s, Inches(0.7), Inches(6.6), Inches(12), Inches(0.4),
             "Permissions are enforced both server-side (HTTP 403 from FastAPI dependencies) "
             "and client-side (UI controls hidden if role is not allowed).",
             size=11, italic=True, color=MUTED)


def slide_dfd():
    s = add_blank_slide()
    add_header_band(s, "Data Flow Diagram (Level 1)", "How data moves through the system")

    # Entities (users)
    user_y = Inches(2.2)
    add_box_with_text(s, Inches(0.7), user_y, Inches(2), Inches(0.7),
                      "Teacher / Staff", fill=ROLE_COLORS["teacher"], size=12)
    add_box_with_text(s, Inches(0.7), user_y + Inches(1.0), Inches(2), Inches(0.7),
                      "Student / Teacher", fill=ROLE_COLORS["student"], size=12)
    add_box_with_text(s, Inches(0.7), user_y + Inches(2.0), Inches(2), Inches(0.7),
                      "Admin", fill=ROLE_COLORS["admin"], size=12)

    # Processes
    add_box_with_text(s, Inches(4.0), Inches(1.8), Inches(2.7), Inches(0.7),
                      "1.0 Authenticate\n(JWT)", fill=ACCENT, size=11)
    add_box_with_text(s, Inches(4.0), Inches(2.8), Inches(2.7), Inches(0.7),
                      "2.0 Ingest Documents", fill=ACCENT, size=11)
    add_box_with_text(s, Inches(4.0), Inches(3.8), Inches(2.7), Inches(0.7),
                      "3.0 Generate Paper", fill=ACCENT, size=11)
    add_box_with_text(s, Inches(4.0), Inches(4.8), Inches(2.7), Inches(0.7),
                      "4.0 Manage Users", fill=ACCENT, size=11)

    # Data stores (right)
    add_box_with_text(s, Inches(8.5), Inches(1.6), Inches(3.5), Inches(0.6),
                      "D1 | Users + Roles", fill=INK, size=11)
    add_box_with_text(s, Inches(8.5), Inches(2.4), Inches(3.5), Inches(0.6),
                      "D2 | Courses + Subjects", fill=INK, size=11)
    add_box_with_text(s, Inches(8.5), Inches(3.2), Inches(3.5), Inches(0.6),
                      "D3 | Documents + Chunks", fill=INK, size=11)
    add_box_with_text(s, Inches(8.5), Inches(4.0), Inches(3.5), Inches(0.6),
                      "D4 | FAISS Vector Index", fill=INK, size=11)
    add_box_with_text(s, Inches(8.5), Inches(4.8), Inches(3.5), Inches(0.6),
                      "D5 | Generated Papers (PDF)", fill=INK, size=11)

    # Arrows users -> processes
    add_arrow(s, Inches(2.7), user_y + Inches(0.35), Inches(4.0), Inches(2.15))   # auth
    add_arrow(s, Inches(2.7), user_y + Inches(0.35), Inches(4.0), Inches(3.15))   # ingest
    add_arrow(s, Inches(2.7), user_y + Inches(1.35), Inches(4.0), Inches(4.15))   # generate
    add_arrow(s, Inches(2.7), user_y + Inches(2.35), Inches(4.0), Inches(5.15))   # admin

    # Arrows processes <-> stores
    add_arrow(s, Inches(6.7), Inches(2.15), Inches(8.5), Inches(1.9))    # auth -> D1
    add_arrow(s, Inches(6.7), Inches(3.15), Inches(8.5), Inches(3.5))    # ingest -> D3
    add_arrow(s, Inches(6.7), Inches(3.15), Inches(8.5), Inches(4.3))    # ingest -> D4
    add_arrow(s, Inches(6.7), Inches(4.15), Inches(8.5), Inches(4.3))    # generate -> D4
    add_arrow(s, Inches(6.7), Inches(4.15), Inches(8.5), Inches(5.1))    # generate -> D5
    add_arrow(s, Inches(6.7), Inches(4.15), Inches(8.5), Inches(2.7))    # generate -> D2
    add_arrow(s, Inches(6.7), Inches(5.15), Inches(8.5), Inches(1.9))    # admin -> D1

    add_text(s, Inches(0.7), Inches(6.6), Inches(12), Inches(0.4),
             "External entities (left) → Processes (centre) → Data stores (right). All arrows are editable connectors.",
             size=11, italic=True, color=MUTED)


def slide_db_schema():
    s = add_blank_slide()
    add_header_band(s, "Database Schema", "Core relational entities")
    tables = [
        ("users",
         ["id PK", "username UNIQUE", "email UNIQUE", "password_hash",
          "full_name", "role", "is_active", "created_at"],
         ROLE_COLORS["admin"]),
        ("courses",
         ["id PK", "name UNIQUE", "code UNIQUE", "description", "created_at"],
         ROLE_COLORS["teacher"]),
        ("subjects",
         ["id PK", "course_id FK→courses", "name", "code", "description", "created_at"],
         ROLE_COLORS["teacher"]),
        ("documents",
         ["id PK", "course_id FK", "subject_id FK", "title",
          "source_type", "source_url", "file_path", "status", "created_at"],
         ROLE_COLORS["staff"]),
        ("embeddings",
         ["id PK", "document_id FK→documents", "chunk_index", "chunk_text",
          "vector_id UNIQUE", "chunk_metadata", "created_at"],
         ROLE_COLORS["staff"]),
        ("generated_papers",
         ["id PK", "course_id FK", "subject_id FK", "title", "slug UNIQUE",
          "output_path", "prompt_payload", "output_payload", "created_at"],
         ROLE_COLORS["student"]),
    ]

    cell_w = Inches(4.0)
    cell_h = Inches(2.0)
    margin_x = Inches(0.5)
    margin_y = Inches(2.0)
    gap = Inches(0.2)

    for idx, (name, cols, color) in enumerate(tables):
        col = idx % 3
        row = idx // 3
        x = margin_x + (cell_w + gap) * col
        y = margin_y + (cell_h + gap) * row
        add_rect(s, x, y, cell_w, cell_h, fill=SURFACE, line_color=color)
        add_box_with_text(s, x, y, cell_w, Inches(0.4), name, fill=color, size=14)
        for i, col_def in enumerate(cols):
            add_text(s, x + Inches(0.18), y + Inches(0.5) + Inches(i * 0.18),
                     cell_w - Inches(0.2), Inches(0.2),
                     "•  " + col_def, size=10, color=INK)


def slide_use_case():
    s = add_blank_slide()
    add_header_band(s, "Use Case Diagram (simplified)", "Who does what")

    # Actors (left)
    actors = [
        ("Admin",   ROLE_COLORS["admin"],   Inches(2.0)),
        ("Teacher", ROLE_COLORS["teacher"], Inches(3.2)),
        ("Student", ROLE_COLORS["student"], Inches(4.4)),
        ("Staff",   ROLE_COLORS["staff"],   Inches(5.6)),
    ]
    for name, color, y in actors:
        add_rect(s, Inches(0.7), y, Inches(0.4), Inches(0.4), fill=color)  # head
        add_rect(s, Inches(0.7), y + Inches(0.4), Inches(0.4), Inches(0.5), fill=color)  # body
        add_text(s, Inches(1.2), y + Inches(0.3), Inches(1.5), Inches(0.4),
                 name, size=13, bold=True, color=INK)

    # System boundary
    add_rect(s, Inches(4.0), Inches(1.85), Inches(8.6), Inches(5.0),
             fill=SURFACE, line_color=ACCENT_DARK)
    add_text(s, Inches(4.15), Inches(1.9), Inches(4), Inches(0.3),
             "ExamForge AI", size=11, bold=True, color=ACCENT_DARK)

    # Use cases inside boundary (ovals approximated as rounded rectangles)
    use_cases = [
        ("Sign in",                   Inches(4.5), Inches(2.3), ["admin", "teacher", "student", "staff"]),
        ("Manage Users",              Inches(4.5), Inches(3.0), ["admin"]),
        ("Manage Catalog",            Inches(4.5), Inches(3.7), ["admin", "teacher"]),
        ("Add Subject",               Inches(4.5), Inches(4.4), ["admin", "teacher", "staff"]),
        ("Upload Document",           Inches(8.6), Inches(2.3), ["admin", "teacher", "staff"]),
        ("Scan Folder",               Inches(8.6), Inches(3.0), ["admin", "teacher", "staff"]),
        ("Generate Paper",            Inches(8.6), Inches(3.7), ["admin", "teacher", "student"]),
        ("Download PDF",              Inches(8.6), Inches(4.4), ["admin", "teacher", "student", "staff"]),
        ("View Generated Papers",     Inches(4.5), Inches(5.1), ["admin", "teacher", "student", "staff"]),
    ]
    for label, x, y, _users in use_cases:
        oval = s.shapes.add_shape(MSO_SHAPE.OVAL, x, y, Inches(3.7), Inches(0.55))
        oval.fill.solid()
        oval.fill.fore_color.rgb = ACCENT
        oval.line.fill.background()
        oval.shadow.inherit = False
        tf = oval.text_frame
        tf.margin_top = Inches(0.05)
        tf.margin_bottom = Inches(0.05)
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        run.text = label
        run.font.size = Pt(12)
        run.font.bold = True
        run.font.color.rgb = WHITE


def slide_module_auth():
    s = add_blank_slide()
    add_header_band(s, "Module 1 — Authentication & RBAC")
    add_bulleted_text(s, Inches(0.7), Inches(1.9), Inches(12), Inches(5), [
        "User stored in `users` table with PBKDF2-HMAC-SHA256 hashed password (100 000 iterations) "
        "and a per-user salt.",
        "Login (`POST /api/auth/login`) verifies the password, then issues a JWT signed with HMAC-SHA256 "
        "containing username, role, user_id, and a 12-hour expiry.",
        "Every protected endpoint depends on `get_current_user` (decodes the token, looks up the user) "
        "or `require_roles(...)` (raises 403 if role not allowed).",
        "Frontend stores the session in `localStorage` under `examforge-session` and exposes it through "
        "an `AuthProvider` React context. A `RouteGuard` redirects guests to `/login?next=...` and shows "
        "an `<AccessDenied>` panel for wrong-role visits.",
        "Admin-only endpoints under `/api/auth/users` allow creating, updating, disabling, and deleting "
        "user accounts. The signed-in admin cannot delete their own row (UI guard + button disabled).",
    ], size=14)


def slide_module_ingestion():
    s = add_blank_slide()
    add_header_band(s, "Module 2 — Document Ingestion")
    add_bulleted_text(s, Inches(0.7), Inches(1.9), Inches(12), Inches(5), [
        "Three ingestion paths: file upload (PDF/DOCX/TXT), scan a local folder, or fetch a URL.",
        "Files are routed to `<storage>/<course>/<subject>/` and parsed by the appropriate library "
        "(pdfplumber + PyMuPDF for PDF, python-docx for DOCX, plain reader for TXT, OCR via Tesseract "
        "as a fallback for scanned PDFs).",
        "Parsed text is split into ~1200-character overlapping chunks (overlap = 150) for retrieval.",
        "Each chunk is embedded with the configured embedding model (or a hashing fallback when offline) "
        "and the vector is stored in FAISS plus the source row in the `embeddings` table.",
        "Metadata, original file path, and processed text path are stored in `documents` so the admin "
        "and staff dashboards can show ingestion status.",
        "Allowed roles: admin, teacher, staff. Students cannot upload — the UI hides controls and the "
        "API returns 403.",
    ], size=14)


def slide_module_generation():
    s = add_blank_slide()
    add_header_band(s, "Module 3 — Paper Generation Pipeline (RAG)")
    add_bulleted_text(s, Inches(0.7), Inches(1.9), Inches(12), Inches(5), [
        "Step 1 — Retrieve: query is `\"<topic> <difficulty>\"`. The embedding service produces a "
        "vector; FAISS returns the top-K nearest chunks, filtered to the requested subject_id.",
        "Step 2 — Prompt: a system prompt + user prompt (with the retrieved context inlined) ask the "
        "LLM to return strict JSON: MCQs, short questions, long questions, source-coverage notes.",
        "Step 3 — Resilient call: if the LLM is unavailable (no key, connection error, malformed JSON), "
        "the service falls back to a templated generator that uses retrieved chunks + the topic to "
        "produce sensible questions in the requested counts.",
        "Step 4 — Assemble: the question payload is wrapped into three exam sections (MCQ, Short, Long) "
        "with notes about source coverage.",
        "Step 5 — Render PDF: ReportLab builds an A4 PDF with title, instructions, sections, and "
        "answer outlines, escaping every text field. The file is saved to "
        "`storage/generated/<unique-slug>.pdf` and a row is added to `generated_papers`.",
        "Step 6 — Respond: the API returns the new paper row + a relative `download_url`. The "
        "frontend's `downloadPaper()` helper fetches with the Bearer token, blobs the response, and "
        "triggers a real browser download.",
    ], size=14)


def slide_screens(title: str, subtitle: str, image_paths: list[Path]):
    s = add_blank_slide()
    add_header_band(s, title, subtitle)

    if len(image_paths) == 1:
        s.shapes.add_picture(str(image_paths[0]), Inches(2.5), Inches(2.0),
                             width=Inches(8.3))
    elif len(image_paths) == 2:
        s.shapes.add_picture(str(image_paths[0]), Inches(0.7), Inches(2.0),
                             width=Inches(6.0))
        s.shapes.add_picture(str(image_paths[1]), Inches(7.0), Inches(2.0),
                             width=Inches(6.0))
    elif len(image_paths) == 3:
        s.shapes.add_picture(str(image_paths[0]), Inches(0.4), Inches(2.0),
                             width=Inches(4.2))
        s.shapes.add_picture(str(image_paths[1]), Inches(4.7), Inches(2.0),
                             width=Inches(4.2))
        s.shapes.add_picture(str(image_paths[2]), Inches(9.0), Inches(2.0),
                             width=Inches(4.2))
    else:
        positions = [
            (Inches(0.4), Inches(2.0)),
            (Inches(6.85), Inches(2.0)),
            (Inches(0.4), Inches(4.85)),
            (Inches(6.85), Inches(4.85)),
        ]
        for path, (x, y) in zip(image_paths, positions):
            s.shapes.add_picture(str(path), x, y, width=Inches(6.0))


def slide_api_endpoints():
    s = add_blank_slide()
    add_header_band(s, "REST API — Selected Endpoints")
    rows = [
        ("Auth",         "POST",   "/api/auth/login",                "public",      "Returns JWT + user"),
        ("Auth",         "GET",    "/api/auth/me",                   "any",         "Current user profile"),
        ("Auth",         "GET",    "/api/auth/users",                "admin",       "List all users"),
        ("Auth",         "POST",   "/api/auth/users",                "admin",       "Create a user"),
        ("Auth",         "PATCH",  "/api/auth/users/{id}",           "admin",       "Update role / status / password"),
        ("Auth",         "DELETE", "/api/auth/users/{id}",           "admin",       "Delete a user"),
        ("Catalog",      "GET",    "/api/courses",                   "public",      "List courses + subjects"),
        ("Catalog",      "POST",   "/api/courses",                   "admin/teacher","Create a course"),
        ("Catalog",      "POST",   "/api/subjects",                  "admin/teacher/staff","Create a subject"),
        ("Documents",    "GET",    "/api/documents",                 "any",         "List indexed docs"),
        ("Documents",    "POST",   "/api/documents/upload",          "admin/teacher/staff","Upload a file"),
        ("Documents",    "POST",   "/api/documents/scan",            "admin/teacher/staff","Scan a local folder"),
        ("Documents",    "POST",   "/api/fetch-documents",           "admin/teacher/staff","Fetch from URL"),
        ("Generation",   "POST",   "/api/generate-questions",        "admin/teacher/student","Question payload only"),
        ("Generation",   "POST",   "/api/generate-paper",            "admin/teacher/student","Full paper + PDF"),
        ("Generation",   "GET",    "/api/generated-papers",          "any",         "List all papers"),
        ("Generation",   "GET",    "/api/generated-papers/{id}/download", "any",    "Stream PDF"),
        ("System",       "GET",    "/api/system/llm-status",         "public",      "Provider + model info"),
    ]
    headers = ["Module", "Method", "Endpoint", "Access", "Description"]
    col_widths = [Inches(1.4), Inches(1.0), Inches(4.5), Inches(2.4), Inches(4.0)]

    diagram_top = Inches(1.95)
    diagram_left = Inches(0.5)

    x = diagram_left
    for i, h in enumerate(headers):
        add_box_with_text(s, x, diagram_top, col_widths[i], Inches(0.3), h, fill=ACCENT_DARK, size=10)
        x += col_widths[i]

    for r, row in enumerate(rows):
        y = diagram_top + Inches(0.3) + Inches(0.25) * r
        x = diagram_left
        for i, cell in enumerate(row):
            add_rect(s, x, y, col_widths[i], Inches(0.25),
                     fill=SURFACE if r % 2 == 0 else CREAM, line_color=LINE)
            add_text(s, x + Inches(0.08), y + Inches(0.02), col_widths[i] - Inches(0.1), Inches(0.22),
                     cell, size=9, color=INK)
            x += col_widths[i]


def slide_testing():
    s = add_blank_slide()
    add_header_band(s, "Testing & Validation")
    suites = [
        ("RBAC smoke test", "scripts/rbac_smoke_test.py", "24",
         "Login flows · negative auth · admin-only endpoints · role guards · admin user CRUD"),
        ("End-to-end workflow", "scripts/e2e_workflow_test.py", "21",
         "Each role's expected journey + token tampering + disabled-then-re-enabled login"),
        ("Role journey", "scripts/role_journey_test.py", "35",
         "Granular per-role checklist: every endpoint either 200 (allowed) or 403 (denied)"),
        ("Generation E2E", "scripts/generation_e2e_test.py", "13",
         "Paper generation as teacher / student · PDF magic bytes · admin listing · request validation"),
        ("Frontend E2E", "scripts/frontend_e2e_test.py", "42",
         "All 13 frontend routes return 200 · login presets render · landing shows public catalog"),
    ]
    diagram_top = Inches(1.95)
    diagram_left = Inches(0.6)
    headers = ["Suite", "File", "Checks", "Coverage"]
    col_widths = [Inches(2.4), Inches(3.5), Inches(1.0), Inches(5.5)]

    x = diagram_left
    for i, h in enumerate(headers):
        add_box_with_text(s, x, diagram_top, col_widths[i], Inches(0.4), h, fill=ACCENT_DARK, size=12)
        x += col_widths[i]

    for r, row in enumerate(suites):
        y = diagram_top + Inches(0.4) + Inches(0.85) * r
        x = diagram_left
        for i, cell in enumerate(row):
            add_rect(s, x, y, col_widths[i], Inches(0.85),
                     fill=SURFACE if r % 2 == 0 else CREAM, line_color=LINE)
            add_text(s, x + Inches(0.12), y + Inches(0.1), col_widths[i] - Inches(0.2), Inches(0.7),
                     cell, size=11, color=INK, bold=(i == 0))
            x += col_widths[i]

    # Total
    add_box_with_text(
        s,
        Inches(0.6),
        Inches(6.6),
        Inches(12.4),
        Inches(0.5),
        "TOTAL  —  135 / 135 automated checks PASS against the live deployment",
        fill=RGBColor(0x1D, 0x6B, 0x3A),
        size=14,
    )


def slide_security():
    s = add_blank_slide()
    add_header_band(s, "Security Considerations")
    add_bulleted_text(s, Inches(0.7), Inches(1.9), Inches(12), Inches(5), [
        "Passwords stored as PBKDF2-HMAC-SHA256 with a per-user 16-byte random salt and 100 000 "
        "iterations — never as plain text.",
        "JWT tokens are signed with HMAC-SHA256 over the project's `SECRET_KEY` and have a "
        "12-hour expiry; tampered signatures are rejected with HTTP 401.",
        "Every mutating endpoint requires a Bearer token; role checks happen via FastAPI dependencies "
        "(`require_roles`) so the response shape is uniform (`HTTP 403` with detail).",
        "Frontend never embeds the token in URLs — even the PDF download uses a `fetch` + `Blob` "
        "pattern so the token sits only in the `Authorization` header.",
        "`.env`, SQLite databases, uploaded source documents, and generated PDFs are excluded from "
        "version control via `.gitignore`.",
        "Pydantic schemas validate every request body — invalid difficulty / role / count values "
        "are rejected with HTTP 422 before any business logic runs.",
        "ReportLab payload renderer escapes every HTML-special character before composing the PDF.",
    ], size=13)


def slide_future_scope():
    s = add_blank_slide()
    add_header_band(s, "Future Scope")
    add_bulleted_text(s, Inches(0.7), Inches(1.9), Inches(12), Inches(5), [
        "Auto-grading: capture student answers and grade MCQs (and short answers via embedding "
        "similarity) inside the platform.",
        "Multi-tenant institutional support: namespace courses, users, and storage per institution "
        "so multiple colleges can share one deployment.",
        "Granular per-course role assignments — e.g. teacher_X is owner of Course Y but can only view "
        "Course Z.",
        "Question difficulty calibration via student performance feedback loop.",
        "Mobile-first responsive design (or a React Native companion app).",
        "Plagiarism / duplicate-question detection across the entire generated-papers corpus.",
        "Background task queue (Celery / RQ) for ingestion of large documents.",
        "Token refresh + revocation list for true server-side logout.",
        "Direct LMS integration (Moodle, Google Classroom) via REST or LTI.",
    ], size=14)


def slide_conclusion():
    s = add_blank_slide()
    add_header_band(s, "Conclusion")
    add_bulleted_text(s, Inches(0.7), Inches(1.9), Inches(12), Inches(5), [
        "ExamForge AI demonstrates how a modern web stack (FastAPI + Next.js) can be combined with "
        "retrieval-augmented generation to solve a concrete academic workflow problem.",
        "The four-tier RBAC system shows that fine-grained permissions can be expressed cleanly with "
        "lightweight JWTs, declarative dependency injection, and role-aware UI shells.",
        "An offline-safe generation fallback proves the system stays useful even when the LLM "
        "provider is unreachable — making it suitable for low-connectivity classrooms.",
        "135 automated checks across five suites validate the auth flow, role guards, generation "
        "pipeline, and PDF download — confidence that the core flows work end-to-end.",
        "The codebase is organised by concern (api / services / models / schemas) and ships with "
        "documentation, screenshots, and a reproducible capture script — ready to be extended into "
        "the future-scope items.",
    ], size=14)


def slide_references():
    s = add_blank_slide()
    add_header_band(s, "References")
    refs = [
        ("FastAPI",        "Sebastián Ramírez — fastapi.tiangolo.com"),
        ("Next.js",        "Vercel — nextjs.org/docs"),
        ("SQLAlchemy 2.0", "Mike Bayer — docs.sqlalchemy.org"),
        ("Pydantic v2",    "Samuel Colvin — docs.pydantic.dev"),
        ("ReportLab",      "ReportLab Inc. — reportlab.com/docs/reportlab-userguide.pdf"),
        ("FAISS",          "Johnson, Douze, Jégou — engineering.fb.com/2017/03/29/data-infrastructure/faiss-a-library-for-efficient-similarity-search/"),
        ("OpenAI API",     "OpenAI — platform.openai.com/docs"),
        ("Ollama",         "Ollama — ollama.com — local LLM runtime, used as offline alternative"),
        ("RAG",            "Lewis et al., 'Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks', 2020"),
        ("JWT (RFC 7519)", "Internet Engineering Task Force — datatracker.ietf.org/doc/html/rfc7519"),
        ("PBKDF2 (RFC 8018)", "Internet Engineering Task Force — datatracker.ietf.org/doc/html/rfc8018"),
        ("OWASP Top Ten",  "OWASP Foundation — owasp.org/www-project-top-ten/"),
    ]
    for i, (name, src) in enumerate(refs):
        y = Inches(1.95 + i * 0.4)
        add_text(s, Inches(0.7), y, Inches(0.5), Inches(0.35),
                 f"[{i+1}]", size=12, bold=True, color=ACCENT)
        add_text(s, Inches(1.2), y, Inches(2.5), Inches(0.35),
                 name, size=12, bold=True, color=INK)
        add_text(s, Inches(3.7), y, Inches(9.4), Inches(0.35),
                 src, size=11, color=MUTED)


def slide_thank_you():
    s = add_blank_slide()
    fill_background(s, CREAM)
    add_rect(s, Inches(0), Inches(0), Inches(0.5), SLIDE_HEIGHT, fill=ACCENT, rounded=False)

    add_text(s, Inches(1.0), Inches(2.6), Inches(11.5), Inches(1.5),
             "Thank You", size=72, bold=True, color=ACCENT_DARK, align=PP_ALIGN.CENTER)

    add_text(s, Inches(1.0), Inches(4.1), Inches(11.5), Inches(0.6),
             "Questions & Discussion", size=22, italic=True, color=MUTED, align=PP_ALIGN.CENTER)

    add_text(s, Inches(1.0), Inches(5.5), Inches(11.5), Inches(0.4),
             "ExamForge AI  —  https://github.com/sandhyavermareeta0303-arch/examforge-ai",
             size=14, color=INK, align=PP_ALIGN.CENTER)

    add_text(s, Inches(1.0), Inches(6.0), Inches(11.5), Inches(0.4),
             "[Your Name]  •  MCA Final Year  •  KIT (AKTU)  •  2025-26",
             size=12, color=MUTED, align=PP_ALIGN.CENTER)


# ---------------------------------------------------------------------------
# Build
# ---------------------------------------------------------------------------

def png(name: str) -> Path:
    p = SCREENS / f"{name}.png"
    if not p.exists():
        raise FileNotFoundError(p)
    return p


def build():
    slide_cover()
    slide_acknowledgement()
    slide_abstract()
    slide_toc()
    slide_introduction()
    slide_problem_statement()
    slide_objectives()
    slide_scope()
    slide_existing_system()
    slide_proposed_system()
    slide_tech_stack()
    slide_architecture()
    slide_component_diagram()
    slide_rbac_matrix()
    slide_dfd()
    slide_db_schema()
    slide_use_case()
    slide_module_auth()
    slide_module_ingestion()
    slide_module_generation()

    slide_screens("Screenshots — Anonymous & Login",
                  "Public landing and unified sign-in page",
                  [png("home-public"), png("login")])
    slide_screens("Screenshots — Admin Dashboard",
                  "Platform totals, courses, documents, and generated papers",
                  [png("admin-dashboard"), png("admin-users")])
    slide_screens("Screenshots — Teacher Workspace",
                  "Teacher home + paper generation form",
                  [png("teacher-workspace"), png("teacher-generate")])
    slide_screens("Screenshots — Student Workspace",
                  "Student home with course tiles + recent papers",
                  [png("student-workspace"), png("student-papers")])
    slide_screens("Screenshots — Staff Workspace & Documents",
                  "Document ingestion focused workspace",
                  [png("staff-workspace"), png("staff-documents")])
    slide_screens("Screenshots — Shared Pages",
                  "Catalog browse + auth-aware download buttons",
                  [png("admin-courses"), png("admin-papers")])
    slide_screens("Screenshots — Access Control",
                  "Login + Access Denied panel for wrong-role visits",
                  [png("login-with-logged-out-banner"), png("access-denied")])

    slide_api_endpoints()
    slide_testing()
    slide_security()
    slide_future_scope()
    slide_conclusion()
    slide_references()
    slide_thank_you()

    # Add page numbers at the very end so we know the total
    total = len(prs.slides)
    for i, slide in enumerate(prs.slides, start=1):
        if i == 1 or i == total:
            continue  # skip cover and thank-you
        add_footer(slide, i, total)

    prs.save(OUTPUT)
    return total


if __name__ == "__main__":
    total = build()
    print(f"Saved {total} slides to {OUTPUT}")
    print(f"Size: {OUTPUT.stat().st_size:,} bytes")
