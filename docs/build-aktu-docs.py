"""Convert synopsis.md and report.md to AKTU-formatted Word documents.

AKTU MCA project-report formatting standards (typical):
- Paper: A4
- Margins: Left 1.5 in, Top/Right/Bottom 1 in
- Font: Times New Roman throughout
- Body: 12 pt, 1.5 line spacing, justified
- Chapter heading (H1): 16 pt, bold, centered, ALL CAPS, page break before
- Section heading (H2): 14 pt, bold, left-aligned
- Sub-section (H3): 13 pt, bold, left-aligned
- Sub-sub-section (H4+): 12 pt, bold, left-aligned
- Table: Times New Roman 11 pt, header row bold and shaded
- Code: Consolas 10 pt with light grey shading
- Page numbers: bottom-centre, arabic numerals

Run:
    python docs/build-aktu-docs.py
Output:
    docs/ExamForge-AI-Synopsis-AKTU.docx
    docs/ExamForge-AI-Report-AKTU.docx
"""
from __future__ import annotations

import re
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.shared import Cm, Inches, Pt, RGBColor


DOCS_DIR = Path(__file__).resolve().parent
SYNOPSIS_MD = DOCS_DIR / "synopsis.md"
REPORT_MD = DOCS_DIR / "report.md"
PAPER_MD = DOCS_DIR / "research-paper.md"
PROGRESS_MD = DOCS_DIR / "progress-report.md"
SYNOPSIS_DOCX = DOCS_DIR / "ExamForge-AI-Synopsis-AKTU.docx"
REPORT_DOCX = DOCS_DIR / "ExamForge-AI-Report-AKTU.docx"
PAPER_DOCX = DOCS_DIR / "ExamForge-AI-Research-Paper-AKTU.docx"
PROGRESS_DOCX = DOCS_DIR / "ExamForge-AI-Progress-Report-AKTU.docx"


# ---------------------------------------------------------------------------
# Style helpers
# ---------------------------------------------------------------------------

FONT_NAME = "Times New Roman"
CODE_FONT = "Consolas"


def set_run_font(run, *, size=12, bold=False, italic=False, font_name=FONT_NAME, color=None):
    run.font.name = font_name
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color is not None:
        run.font.color.rgb = color
    # Ensure East-Asian and complex-script fonts also use the same face.
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), font_name)


def set_paragraph_format(p, *, alignment=None, line_spacing=1.5, space_before=0, space_after=6, indent=None):
    if alignment is not None:
        p.alignment = alignment
    pf = p.paragraph_format
    pf.line_spacing = line_spacing
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    if indent is not None:
        pf.left_indent = Inches(indent)


def add_page_break(doc):
    p = doc.add_paragraph()
    p.add_run().add_break(WD_BREAK.PAGE)


def add_heading(doc, text, *, level=1, page_break_before=False):
    if page_break_before:
        add_page_break(doc)
    p = doc.add_paragraph()
    if level == 1:
        size, bold, align = 16, True, WD_ALIGN_PARAGRAPH.CENTER
        text = text.upper()
        space_before, space_after = 12, 18
    elif level == 2:
        size, bold, align = 14, True, WD_ALIGN_PARAGRAPH.LEFT
        space_before, space_after = 16, 8
    elif level == 3:
        size, bold, align = 13, True, WD_ALIGN_PARAGRAPH.LEFT
        space_before, space_after = 12, 6
    else:
        size, bold, align = 12, True, WD_ALIGN_PARAGRAPH.LEFT
        space_before, space_after = 10, 4
    set_paragraph_format(p, alignment=align, line_spacing=1.15,
                         space_before=space_before, space_after=space_after)
    run = p.add_run(text)
    set_run_font(run, size=size, bold=bold)
    return p


def add_paragraph(doc, text, *, italic=False, alignment=WD_ALIGN_PARAGRAPH.JUSTIFY, indent=None):
    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=alignment, line_spacing=1.5,
                         space_before=0, space_after=6, indent=indent)
    add_inline_runs(p, text, base_italic=italic)
    return p


IMAGE_LINE_PATTERN = re.compile(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$")


def add_image_block(doc, alt: str, path_str: str, *, base_dir: Path):
    candidate = (base_dir / path_str).resolve()
    if not candidate.exists():
        # fall back to a placeholder paragraph
        p = doc.add_paragraph()
        set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15,
                             space_before=4, space_after=4)
        run = p.add_run(f"[image not found: {path_str}]")
        set_run_font(run, size=11, italic=True)
        return
    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15,
                         space_before=8, space_after=4)
    run = p.add_run()
    run.add_picture(str(candidate), width=Inches(5.5))
    if alt:
        cap = doc.add_paragraph()
        set_paragraph_format(cap, alignment=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15,
                             space_before=0, space_after=8)
        run = cap.add_run(alt)
        set_run_font(run, size=10, italic=True)


# ---------------------------------------------------------------------------
# Inline markdown handling: **bold**, *italic*, `code`, [text](url)
# ---------------------------------------------------------------------------

INLINE_PATTERN = re.compile(
    r"(\*\*[^*]+\*\*)"          # bold
    r"|(\*[^*]+\*)"              # italic (single)
    r"|(`[^`]+`)"                # inline code
    r"|(!\[[^\]]*\]\([^)]+\))"  # image (skipped in inline context)
    r"|(\[[^\]]+\]\([^)]+\))"   # link [text](url)
)


def add_inline_runs(paragraph, text: str, *, base_size=12, base_bold=False, base_italic=False):
    """Walk a string and emit runs honouring **bold**, *italic*, `code`, and [link](url)."""
    if not text:
        return
    pos = 0
    for match in INLINE_PATTERN.finditer(text):
        # plain text before the match
        if match.start() > pos:
            run = paragraph.add_run(text[pos:match.start()])
            set_run_font(run, size=base_size, bold=base_bold, italic=base_italic)
        chunk = match.group(0)
        if chunk.startswith("**"):
            run = paragraph.add_run(chunk[2:-2])
            set_run_font(run, size=base_size, bold=True, italic=base_italic)
        elif chunk.startswith("*"):
            run = paragraph.add_run(chunk[1:-1])
            set_run_font(run, size=base_size, bold=base_bold, italic=True)
        elif chunk.startswith("`"):
            run = paragraph.add_run(chunk[1:-1])
            set_run_font(run, size=base_size - 1, bold=base_bold, italic=base_italic, font_name=CODE_FONT)
            shade_run(run, "EFEFEF")
        elif chunk.startswith("!["):
            # Inline image — skip silently; images on their own line are handled at block level.
            pass
        elif chunk.startswith("["):
            inner = re.match(r"\[([^\]]+)\]\(([^)]+)\)", chunk)
            link_text, link_url = inner.group(1), inner.group(2)
            display = link_text if link_url.startswith("#") else f"{link_text} ({link_url})"
            run = paragraph.add_run(display)
            set_run_font(run, size=base_size, bold=base_bold, italic=base_italic, color=RGBColor(0x0B, 0x4F, 0x9C))
        pos = match.end()
    if pos < len(text):
        run = paragraph.add_run(text[pos:])
        set_run_font(run, size=base_size, bold=base_bold, italic=base_italic)


def shade_run(run, hex_color: str):
    rPr = run._element.get_or_add_rPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    rPr.append(shd)


def shade_cell(cell, hex_color: str):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tc_pr.append(shd)


# ---------------------------------------------------------------------------
# Block-level handlers
# ---------------------------------------------------------------------------

def add_code_block(doc, code_lines: list[str]):
    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.0,
                         space_before=4, space_after=8, indent=0.1)
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), "F4F4F4")
    pPr.append(shd)
    for i, line in enumerate(code_lines):
        if i > 0:
            p.add_run().add_break()
        run = p.add_run(line if line else " ")
        set_run_font(run, size=10, font_name=CODE_FONT)


def add_table_block(doc, header: list[str], rows: list[list[str]]):
    table = doc.add_table(rows=1 + len(rows), cols=len(header))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"

    # Header
    hdr = table.rows[0].cells
    for i, label in enumerate(header):
        cell = hdr[i]
        # clear default empty paragraph and add formatted run
        cell.text = ""
        p = cell.paragraphs[0]
        set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15,
                             space_before=2, space_after=2)
        run = p.add_run(label.strip())
        set_run_font(run, size=11, bold=True)
        shade_cell(cell, "EAEAEA")

    # Body
    for r, row in enumerate(rows):
        body_cells = table.rows[r + 1].cells
        for c, cell_text in enumerate(row):
            if c >= len(body_cells):
                break
            cell = body_cells[c]
            cell.text = ""
            p = cell.paragraphs[0]
            set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.15,
                                 space_before=2, space_after=2)
            add_inline_runs(p, cell_text.strip(), base_size=11)


def add_bullet(doc, text: str, *, level: int = 0):
    p = doc.add_paragraph(style="List Bullet" if level == 0 else "List Bullet 2")
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5,
                         space_before=0, space_after=4)
    add_inline_runs(p, text)
    return p


def add_numbered(doc, text: str):
    p = doc.add_paragraph(style="List Number")
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5,
                         space_before=0, space_after=4)
    add_inline_runs(p, text)
    return p


# ---------------------------------------------------------------------------
# Page and document setup
# ---------------------------------------------------------------------------

def configure_page(doc):
    section = doc.sections[0]
    section.page_height = Cm(29.7)  # A4
    section.page_width = Cm(21.0)
    section.left_margin = Inches(1.5)
    section.right_margin = Inches(1.0)
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)


def add_page_number_footer(doc):
    section = doc.sections[0]
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    run = p.add_run()
    set_run_font(run, size=11)

    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE   \\* MERGEFORMAT"
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    placeholder = OxmlElement("w:t")
    placeholder.text = "1"
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")

    run._r.append(fld_begin)
    run._r.append(instr)
    run._r.append(fld_sep)
    run._r.append(placeholder)
    run._r.append(fld_end)


def configure_default_style(doc):
    style = doc.styles["Normal"]
    style.font.name = FONT_NAME
    style.font.size = Pt(12)
    rPr = style.element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), FONT_NAME)


# ---------------------------------------------------------------------------
# Markdown parser (block-level)
# ---------------------------------------------------------------------------

def parse_table_row(line: str) -> list[str] | None:
    if not line.strip().startswith("|") or not line.strip().endswith("|"):
        return None
    parts = [p.strip() for p in line.strip().strip("|").split("|")]
    return parts


def is_table_separator(line: str) -> bool:
    cells = parse_table_row(line)
    if cells is None:
        return False
    return all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c)


def render_markdown(doc, md_text: str, *, base_dir: Path):
    lines = md_text.replace("\r\n", "\n").split("\n")
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # Skip blank
        if not stripped:
            i += 1
            continue

        # Horizontal rule → just skip (already a section divider visually)
        if re.fullmatch(r"-{3,}|_{3,}|\*{3,}", stripped):
            i += 1
            continue

        # Code fence
        if stripped.startswith("```"):
            i += 1
            code_lines = []
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1  # skip closing fence
            add_code_block(doc, code_lines)
            continue

        # Image on its own line: ![alt](path)
        img_m = IMAGE_LINE_PATTERN.match(stripped)
        if img_m:
            add_image_block(doc, img_m.group(1), img_m.group(2), base_dir=base_dir)
            i += 1
            continue

        # Headings
        m = re.match(r"^(#{1,6})\s+(.+)$", stripped)
        if m:
            hashes, text = m.group(1), m.group(2).strip()
            level = len(hashes)
            page_break = (level == 1)
            # Strip wrapping ** from headings to avoid double-bold
            text = re.sub(r"^\*\*(.+)\*\*$", r"\1", text)
            add_heading(doc, text, level=level, page_break_before=page_break)
            i += 1
            continue

        # Tables: a header row whose next line is the separator
        if parse_table_row(line) and i + 1 < n and is_table_separator(lines[i + 1]):
            header = parse_table_row(line)
            i += 2
            rows = []
            while i < n and parse_table_row(lines[i]):
                rows.append(parse_table_row(lines[i]))
                i += 1
            add_table_block(doc, header, rows)
            continue

        # Bullet list
        if re.match(r"^\s*[-*+]\s+", line):
            while i < n and re.match(r"^\s*[-*+]\s+", lines[i]):
                indent = len(lines[i]) - len(lines[i].lstrip())
                level = 0 if indent < 2 else 1
                bullet_text = re.sub(r"^\s*[-*+]\s+", "", lines[i])
                add_bullet(doc, bullet_text, level=level)
                i += 1
            continue

        # Numbered list
        if re.match(r"^\s*\d+\.\s+", line):
            while i < n and re.match(r"^\s*\d+\.\s+", lines[i]):
                num_text = re.sub(r"^\s*\d+\.\s+", "", lines[i])
                add_numbered(doc, num_text)
                i += 1
            continue

        # Block-quote
        if stripped.startswith(">"):
            quote_lines = []
            while i < n and lines[i].lstrip().startswith(">"):
                quote_lines.append(lines[i].lstrip()[1:].lstrip())
                i += 1
            add_paragraph(doc, " ".join(quote_lines), italic=True, indent=0.5)
            continue

        # Plain paragraph (collect until blank line or block boundary)
        para_lines = [line]
        i += 1
        while i < n:
            nxt = lines[i]
            if (
                not nxt.strip()
                or nxt.strip().startswith("#")
                or nxt.strip().startswith("```")
                or re.match(r"^\s*[-*+]\s+", nxt)
                or re.match(r"^\s*\d+\.\s+", nxt)
                or (parse_table_row(nxt) and i + 1 < n and is_table_separator(lines[i + 1]))
                or nxt.strip().startswith(">")
                or re.fullmatch(r"-{3,}|_{3,}|\*{3,}", nxt.strip())
            ):
                break
            para_lines.append(nxt)
            i += 1
        text = " ".join(l.strip() for l in para_lines)
        add_paragraph(doc, text)


# ---------------------------------------------------------------------------
# Front-matter cover page (AKTU style)
# ---------------------------------------------------------------------------

def add_aktu_cover(doc, *, title: str, subtitle: str, doc_kind: str):
    """Add the AKTU-style cover page used for both synopsis and report."""
    section = doc.sections[0]

    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15,
                         space_before=0, space_after=12)
    run = p.add_run(doc_kind)
    set_run_font(run, size=14, bold=True)

    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=18)
    run = p.add_run("ON")
    set_run_font(run, size=12, bold=True)

    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.2, space_after=4)
    run = p.add_run(title.upper())
    set_run_font(run, size=20, bold=True)

    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.2, space_after=24)
    run = p.add_run(subtitle)
    set_run_font(run, size=13, italic=True)

    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.5, space_after=8)
    run = p.add_run("Submitted in partial fulfilment of the requirements")
    set_run_font(run, size=12)
    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.5, space_after=8)
    run = p.add_run("for the award of the degree of")
    set_run_font(run, size=12)
    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.5, space_after=24)
    run = p.add_run("MASTER OF COMPUTER APPLICATIONS")
    set_run_font(run, size=14, bold=True)

    # Submitted by / Under guidance of
    submission_rows = [
        ("Submitted By:", "[Your Name]", "[Your Roll Number]"),
    ]
    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
    run = p.add_run("Submitted By")
    set_run_font(run, size=12, bold=True)
    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
    run = p.add_run("[Your Name]")
    set_run_font(run, size=14, bold=True)
    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=18)
    run = p.add_run("Roll No: [Your Roll Number]")
    set_run_font(run, size=12)

    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
    run = p.add_run("Under the Supervision of")
    set_run_font(run, size=12, bold=True)
    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
    run = p.add_run("[Supervisor's Name]")
    set_run_font(run, size=14, bold=True)
    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=24)
    run = p.add_run("Department of Computer Applications")
    set_run_font(run, size=12, italic=True)

    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
    run = p.add_run("DEPARTMENT OF COMPUTER APPLICATIONS")
    set_run_font(run, size=12, bold=True)
    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
    run = p.add_run("KIT — Kanpur Institute of Technology")
    set_run_font(run, size=14, bold=True)
    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
    run = p.add_run("Affiliated to")
    set_run_font(run, size=11, italic=True)
    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
    run = p.add_run("Dr. A.P.J. Abdul Kalam Technical University, Lucknow (U.P.) India")
    set_run_font(run, size=12, bold=True)
    p = doc.add_paragraph()
    set_paragraph_format(p, alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=12)
    run = p.add_run("Academic Session: 2025 – 2026")
    set_run_font(run, size=12)

    add_page_break(doc)


# ---------------------------------------------------------------------------
# Build a single document
# ---------------------------------------------------------------------------

def build(md_path: Path, docx_path: Path, *, doc_kind: str, title: str, subtitle: str, strip_until_after_pattern: str | None = None):
    doc = Document()
    configure_default_style(doc)
    configure_page(doc)
    add_page_number_footer(doc)

    # Cover page
    add_aktu_cover(doc, title=title, subtitle=subtitle, doc_kind=doc_kind)

    md_text = md_path.read_text(encoding="utf-8")

    # Optionally strip everything up to and including a marker
    # (the source markdowns have their own cover-page metadata that we don't want to repeat)
    if strip_until_after_pattern:
        m = re.search(strip_until_after_pattern, md_text, re.MULTILINE)
        if m:
            md_text = md_text[m.end():]

    render_markdown(doc, md_text, base_dir=md_path.parent)

    doc.save(str(docx_path))
    return docx_path


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print("Building AKTU-formatted Word documents...\n")

    # Synopsis: skip the first big heading + meta block; main TOC starts at "## Table of Contents"
    p = build(
        SYNOPSIS_MD,
        SYNOPSIS_DOCX,
        doc_kind="A PROJECT SYNOPSIS",
        title="ExamForge AI",
        subtitle="A Role-Based, Retrieval-Grounded Question and Sample-Paper Generator",
        strip_until_after_pattern=r"^## Table of Contents",
    )
    print(f"  -> {p.relative_to(DOCS_DIR.parent)}  ({p.stat().st_size:,} bytes)")

    # Report: skip the front-matter that's already in our cover page
    p = build(
        REPORT_MD,
        REPORT_DOCX,
        doc_kind="A PROJECT REPORT",
        title="ExamForge AI",
        subtitle="A Role-Based, Retrieval-Grounded Question and Sample-Paper Generator",
        strip_until_after_pattern=r"^## Table of Contents",
    )
    print(f"  -> {p.relative_to(DOCS_DIR.parent)}  ({p.stat().st_size:,} bytes)")

    # Research paper: keep the entire body (the paper title, authors and
    # abstract are the actual paper content and should follow the cover page).
    p = build(
        PAPER_MD,
        PAPER_DOCX,
        doc_kind="A RESEARCH PAPER",
        title="ExamForge AI",
        subtitle="A Role-Based, Retrieval-Grounded Framework for Self-Hostable Academic Question and Sample-Paper Generation",
        strip_until_after_pattern=r"^# ExamForge AI:",
    )
    print(f"  -> {p.relative_to(DOCS_DIR.parent)}  ({p.stat().st_size:,} bytes)")

    # Progress report: skip only the front-matter title block that's already
    # captured in our cover page. The "## Team Members" heading and table
    # MUST be preserved.
    p = build(
        PROGRESS_MD,
        PROGRESS_DOCX,
        doc_kind="A PROJECT PROGRESS REPORT",
        title="ExamForge AI",
        subtitle="A Role-Based, Retrieval-Grounded Question and Sample-Paper Generator",
        strip_until_after_pattern=r"^\| Repository \|.*\|$",
    )
    print(f"  -> {p.relative_to(DOCS_DIR.parent)}  ({p.stat().st_size:,} bytes)")
    print("\nDone.")


if __name__ == "__main__":
    main()
