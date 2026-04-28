from html import escape
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer


def _safe(value) -> str:
    if value is None:
        return ""
    return escape(str(value))


class PaperPdfGenerator:
    def render(self, output_path: Path, paper_payload: dict) -> None:
        styles = getSampleStyleSheet()
        section_style = ParagraphStyle(name="Section", parent=styles["Heading2"], spaceAfter=8, spaceBefore=14)
        body_style = styles["BodyText"]
        small_style = ParagraphStyle(name="Small", parent=body_style, fontSize=9, textColor="grey")

        title = _safe(paper_payload.get("title", "Untitled Paper"))
        instructions = _safe(paper_payload.get("instructions", "Answer all questions."))

        story = [Paragraph(title, styles["Title"]), Spacer(1, 12)]
        story.append(Paragraph(f"<i>Instructions:</i> {instructions}", body_style))
        story.append(Spacer(1, 12))

        for section in paper_payload.get("sections", []) or []:
            story.append(Paragraph(_safe(section.get("name", "Section")), section_style))
            for index, question in enumerate(section.get("questions", []) or [], start=1):
                if not isinstance(question, dict):
                    continue
                q_text = _safe(question.get("question", ""))
                story.append(Paragraph(f"<b>{index}.</b> {q_text}", body_style))
                options = question.get("options")
                if isinstance(options, list) and options:
                    option_lines = "<br/>".join(_safe(opt) for opt in options)
                    story.append(Paragraph(option_lines, body_style))
                points = question.get("answer_points") or question.get("answer_outline")
                if isinstance(points, list) and points:
                    bullets = "<br/>".join(f"• {_safe(p)}" for p in points)
                    story.append(Paragraph(bullets, small_style))
                story.append(Spacer(1, 8))

        notes = paper_payload.get("notes")
        if isinstance(notes, list) and notes:
            story.append(Spacer(1, 12))
            story.append(Paragraph("Source coverage notes", section_style))
            for note in notes:
                story.append(Paragraph(f"• {_safe(note)}", small_style))

        doc = SimpleDocTemplate(str(output_path), pagesize=A4)
        doc.build(story)
