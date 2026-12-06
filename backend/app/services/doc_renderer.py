"""
Testora Quiz Dual-Format Educational Document Renderer (PDF + Editable Word DOCX).
Generates publication-grade branded documents from structured note specifications,
embedding the official Testora Quiz brand logo, metadata cover page, TOC,
conceptual explanations, definition matrices, flow diagrams, worked examples,
code blocks, practice MCQs, answer keys, explanations, revision summary, and references.
"""
from __future__ import annotations

import hashlib
from io import BytesIO
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from xml.sax.saxutils import escape as _xml_escape

from docx import Document as DocxDocument
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor
from pypdf import PdfReader
from reportlab.graphics.shapes import Drawing, Line, Polygon, Rect, String
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    Image as RLImage,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

BRAND_DIR = Path(__file__).resolve().parent.parent / "static" / "brand"
OFFICIAL_LOGO_PNG = BRAND_DIR / "testora_logo.png"
OFFICIAL_ICON_PNG = BRAND_DIR / "testora_icon.png"

PDF_SAFE_TRANSLATIONS = str.maketrans({
    "\u2265": ">=",
    "\u2264": "<=",
    "\u2260": "!=",
    "\u2248": "~=",
    "\u00b1": "+/-",
    "\u00d7": "x",
    "\u00f7": "/",
    "\u2192": "->",
    "\u2190": "<-",
    "\u21d2": "=>",
    "\u21d4": "<=>",
    "\u221a": "sqrt",
    "\u221e": "infinity",
    "\u2211": "Sum",
    "\u220f": "Prod",
    "\u222b": "Integral",
    "\u2202": "d",
    "\u2206": "Delta",
    "\u0394": "Delta",
    "\u03a9": "Ohm",
    "\u03b1": "alpha",
    "\u03b2": "beta",
    "\u03b3": "gamma",
    "\u03b4": "delta",
    "\u03b5": "epsilon",
    "\u03b8": "theta",
    "\u03bb": "lambda",
    "\u03bc": "mu",
    "\u03c0": "pi",
    "\u03c1": "rho",
    "\u03c3": "sigma",
    "\u03c6": "phi",
    "\u03c9": "omega",
    "\u00b2": "^2",
    "\u00b3": "^3",
    "\u00b0": " deg",
    "\u2022": "-",
    "\u2014": "--",
    "\u2013": "-",
    "\u2018": "'",
    "\u2019": "'",
    "\u201c": '"',
    "\u201d": '"',
    "\u2026": "...",
    "\u2713": "[OK]",
    "\u2717": "[X]",
})


def _pdf_text(val: Any) -> str:
    s = str(val or "").translate(PDF_SAFE_TRANSLATIONS)
    s = "".join(ch if ord(ch) < 256 else " " for ch in s)
    return _xml_escape(s)


def _docx_clean(val: Any) -> str:
    return str(val or "").strip()


def _build_flow_diagram(nodes: List[str], title: str = "Concept Flow") -> Drawing:
    """Renders a clean horizontal or wrapped block-arrow conceptual diagram for PDF."""
    nodes = [str(n).translate(PDF_SAFE_TRANSLATIONS)[:26] for n in (nodes or [])[:5]]
    width = 166 * mm
    height = 30 * mm
    d = Drawing(width, height)
    if not nodes:
        return d

    d.add(String(0, height - 6 * mm, f"Diagram: {title}"[:65], fontName="Helvetica-Bold", fontSize=9, fillColor=colors.HexColor("#1E3A8A")))
    count = len(nodes)
    gap = 6 * mm
    box_w = (width - (count - 1) * gap) / count
    box_h = 14 * mm
    y = 4 * mm
    palette = ["#EFF6FF", "#EEF2FF", "#ECFEFF", "#ECFDF5", "#FFF7ED"]
    borders = ["#2563EB", "#4F46E5", "#0891B2", "#059669", "#EA580C"]

    for i, label in enumerate(nodes):
        x = i * (box_w + gap)
        d.add(
            Rect(
                x,
                y,
                box_w,
                box_h,
                rx=3,
                ry=3,
                fillColor=colors.HexColor(palette[i % len(palette)]),
                strokeColor=colors.HexColor(borders[i % len(borders)]),
                strokeWidth=1.1,
            )
        )
        # Split long label on two short lines centered in box
        words = label.split()
        mid = max(1, len(words) // 2)
        if len(label) > 15 and len(words) > 1:
            l1 = " ".join(words[:mid])
            l2 = " ".join(words[mid:])
            d.add(String(x + box_w / 2.0, y + 8.5 * mm, l1, fontName="Helvetica-Bold", fontSize=7.2, fillColor=colors.HexColor("#0F172A"), textAnchor="middle"))
            d.add(String(x + box_w / 2.0, y + 3.8 * mm, l2, fontName="Helvetica-Bold", fontSize=7.2, fillColor=colors.HexColor("#0F172A"), textAnchor="middle"))
        else:
            d.add(String(x + box_w / 2.0, y + 5.6 * mm, label, fontName="Helvetica-Bold", fontSize=7.5, fillColor=colors.HexColor("#0F172A"), textAnchor="middle"))

        if i < count - 1:
            ax1 = x + box_w + 1 * mm
            ax2 = x + box_w + gap - 1 * mm
            ay = y + box_h / 2.0
            d.add(Line(ax1, ay, ax2, ay, strokeColor=colors.HexColor("#475569"), strokeWidth=1.2))
            d.add(Polygon([ax2 - 2 * mm, ay + 1.3 * mm, ax2, ay, ax2 - 2 * mm, ay - 1.3 * mm], fillColor=colors.HexColor("#475569"), strokeWidth=0))

    return d


def render_study_note_pdf(spec: Dict[str, Any]) -> Tuple[bytes, int]:
    """Renders a full Testora Quiz branded multi-page PDF and returns (bytes, page_count)."""
    buf = BytesIO()
    doc = SimpleDocTemplate(
        buf,
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=20 * mm,
        bottomMargin=18 * mm,
        title=str(spec.get("title", "Testora Quiz Study Notes"))[:120],
        author="Testora Quiz Academic & Placement Team",
    )

    styles = getSampleStyleSheet()
    cover_title = ParagraphStyle(
        "CoverTitle", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=22,
        leading=27, textColor=colors.HexColor("#0F172A"), alignment=TA_LEFT, spaceAfter=8
    )
    cover_sub = ParagraphStyle(
        "CoverSub", parent=styles["Normal"], fontName="Helvetica", fontSize=11,
        leading=16, textColor=colors.HexColor("#334155"), spaceAfter=12
    )
    h1_style = ParagraphStyle(
        "H1Brand", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=14,
        leading=18, textColor=colors.HexColor("#1D4ED8"), spaceBefore=10, spaceAfter=6
    )
    h2_style = ParagraphStyle(
        "H2Brand", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=11.5,
        leading=15, textColor=colors.HexColor("#0F172A"), spaceBefore=8, spaceAfter=4
    )
    body_style = ParagraphStyle(
        "BodyTextBrand", parent=styles["Normal"], fontName="Helvetica", fontSize=9.6,
        leading=14.2, textColor=colors.HexColor("#1E293B"), spaceAfter=5
    )
    bullet_style = ParagraphStyle(
        "BulletBrand", parent=body_style, leftIndent=12, firstLineIndent=-8, spaceAfter=3.5
    )
    formula_style = ParagraphStyle(
        "FormulaBrand", parent=styles["Normal"], fontName="Courier-Bold", fontSize=9,
        leading=13, textColor=colors.HexColor("#0F172A"), backColor=colors.HexColor("#EFF6FF"),
        borderPadding=6, leftIndent=6, rightIndent=6, spaceBefore=3, spaceAfter=6
    )
    code_style = ParagraphStyle(
        "CodeBrand", parent=styles["Normal"], fontName="Courier", fontSize=8.4,
        leading=11.5, textColor=colors.HexColor("#0F172A"), backColor=colors.HexColor("#F1F5F9"),
        borderPadding=7, leftIndent=6, rightIndent=6, spaceBefore=3, spaceAfter=6
    )
    callout_style = ParagraphStyle(
        "CalloutBrand", parent=body_style, backColor=colors.HexColor("#FFF7ED"),
        borderPadding=7, textColor=colors.HexColor("#7C2D12"), spaceBefore=4, spaceAfter=6
    )
    small_cell = ParagraphStyle(
        "SmallCell", parent=styles["Normal"], fontName="Helvetica", fontSize=8.5,
        leading=11.5, textColor=colors.HexColor("#1E293B")
    )
    small_cell_hdr = ParagraphStyle(
        "SmallCellHdr", parent=small_cell, fontName="Helvetica-Bold",
        textColor=colors.white
    )

    story: List[Any] = []
    avail_w = A4[0] - 36 * mm

    # ---------------- COVER PAGE ----------------
    if OFFICIAL_LOGO_PNG.exists():
        logo_img = RLImage(str(OFFICIAL_LOGO_PNG), width=56 * mm, height=17.1 * mm)
        logo_img.hAlign = "LEFT"
        story.append(logo_img)
        story.append(Spacer(1, 5 * mm))

    cat_disp = spec.get("category_display", "Study Material")
    subcat = spec.get("subcategory") or spec.get("subject") or "Core Module"
    exam_name = spec.get("exam_name") or spec.get("company_name") or "Competitive & Placement Prep"
    difficulty = spec.get("difficulty", "Intermediate")
    version = spec.get("version", "1.0")
    last_rev = spec.get("last_reviewed", "2026-12-05")

    pill_tbl = Table(
        [[Paragraph(f"<b>{_pdf_text(cat_disp.upper())}</b>  |  {_pdf_text(subcat)}  |  <b>{_pdf_text(difficulty.upper())}</b>", small_cell_hdr)]],
        colWidths=[avail_w],
    )
    pill_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#1D4ED8")),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(pill_tbl)
    story.append(Spacer(1, 6 * mm))

    story.append(Paragraph(_pdf_text(spec["title"]), cover_title))
    story.append(Paragraph(_pdf_text(spec["description"]), cover_sub))

    meta_rows = [
        [Paragraph("<b>Attribute</b>", small_cell_hdr), Paragraph("<b>Specification</b>", small_cell_hdr)],
        [Paragraph("Target Examination / Audience", small_cell), Paragraph(_pdf_text(f"{exam_name} - {spec.get('target_audience', 'Students, Graduates & Aspirants')}"), small_cell)],
        [Paragraph("Subject & Core Topic", small_cell), Paragraph(_pdf_text(f"{spec.get('subject', subcat)} | {spec.get('topic', spec['title'])}"), small_cell)],
        [Paragraph("Difficulty & Formats", small_cell), Paragraph(_pdf_text(f"{difficulty} | Searchable PDF & Editable Word DOCX"), small_cell)],
        [Paragraph("Document Version & Review Date", small_cell), Paragraph(_pdf_text(f"v{version} | Reviewed: {last_rev}"), small_cell)],
        [Paragraph("Official Learning Portal", small_cell), Paragraph("https://testoraquiz.com", small_cell)],
    ]
    meta_tbl = Table(meta_rows, colWidths=[58 * mm, avail_w - 58 * mm])
    meta_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0F172A")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#F8FAFC"), colors.white]),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
    ]))
    story.append(meta_tbl)
    story.append(Spacer(1, 6 * mm))

    story.append(Paragraph("Learning Objectives", h2_style))
    for obj in spec.get("learning_objectives", []):
        story.append(Paragraph(f"- {_pdf_text(obj)}", bullet_style))

    story.append(Spacer(1, 5 * mm))
    story.append(Paragraph(
        _pdf_text(
            spec.get(
                "editorial_note",
                "Editorial Standard: Original instructional notes authored for Testora Quiz Learners. "
                "Verified examination rules and official portals are cited at the end; illustrative practice questions "
                "are designed for concept mastery and never misrepresented as leaked official papers."
            )
        ),
        callout_style,
    ))
    story.append(PageBreak())

    # ---------------- TABLE OF CONTENTS & PREREQUISITES ----------------
    story.append(Paragraph("Table of Contents & Syllabus Scope", h1_style))
    toc_rows = [
        [Paragraph("<b>Section</b>", small_cell_hdr), Paragraph("<b>Module Title</b>", small_cell_hdr)],
        [Paragraph("1", small_cell), Paragraph("Prerequisites, Weightage & Concept Map", small_cell)],
    ]
    for idx, c in enumerate(spec.get("concepts", []), start=2):
        toc_rows.append([Paragraph(str(idx), small_cell), Paragraph(_pdf_text(c["heading"]), small_cell)])
    next_sec = len(spec.get("concepts", [])) + 2
    if spec.get("code_examples"):
        toc_rows.append([Paragraph(str(next_sec), small_cell), Paragraph("Annotated Code & Implementation Walkthroughs", small_cell)])
        next_sec += 1
    toc_rows.append([Paragraph(str(next_sec), small_cell), Paragraph("Worked Solved Examples & Step-by-Step Derivations", small_cell)])
    toc_rows.append([Paragraph(str(next_sec + 1), small_cell), Paragraph("Common Pitfalls, Exam Shortcuts & Formula Sheet", small_cell)])
    toc_rows.append([Paragraph(str(next_sec + 2), small_cell), Paragraph("Practice Question Set, Answer Key & Detailed Explanations", small_cell)])
    toc_rows.append([Paragraph(str(next_sec + 3), small_cell), Paragraph("Quick Revision Summary & Authoritative References", small_cell)])

    toc_tbl = Table(toc_rows, colWidths=[22 * mm, avail_w - 22 * mm])
    toc_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E3A8A")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(toc_tbl)
    story.append(Spacer(1, 5 * mm))

    if spec.get("prerequisites") or spec.get("syllabus_weightage"):
        story.append(Paragraph("1. Prerequisites & Exam Relevance", h2_style))
        if spec.get("prerequisites"):
            story.append(Paragraph(f"<b>Prerequisites:</b> {_pdf_text(spec['prerequisites'])}", body_style))
        if spec.get("syllabus_weightage"):
            story.append(Paragraph(f"<b>Examination Relevance:</b> {_pdf_text(spec['syllabus_weightage'])}", body_style))

    if spec.get("diagram_nodes"):
        story.append(Spacer(1, 3 * mm))
        story.append(_build_flow_diagram(spec["diagram_nodes"], spec.get("diagram_title", spec.get("topic", "Conceptual Pipeline"))))
        story.append(Spacer(1, 4 * mm))

    # ---------------- CORE CONCEPTS ----------------
    story.append(Paragraph("Core Concepts, Definitions & Formulas", h1_style))
    for idx, sec in enumerate(spec.get("concepts", []), start=1):
        story.append(Paragraph(f"{idx}. {_pdf_text(sec['heading'])}", h2_style))
        for para in sec.get("paragraphs", []):
            story.append(Paragraph(_pdf_text(para), body_style))
        if sec.get("summary"):
            story.append(Paragraph(_pdf_text(sec["summary"]), body_style))
        for pt in sec.get("points", []):
            story.append(Paragraph(f"- {_pdf_text(pt)}", bullet_style))
        for fml in sec.get("formulas", []):
            story.append(Paragraph(_pdf_text(fml), formula_style))
        if sec.get("table"):
            t_data = sec["table"]
            headers = t_data.get("headers", [])
            rows = t_data.get("rows", [])
            if headers and rows:
                ncols = len(headers)
                col_w = [avail_w / ncols] * ncols
                tbl_matrix = [[Paragraph(_pdf_text(h), small_cell_hdr) for h in headers]]
                for row in rows:
                    tbl_matrix.append([Paragraph(_pdf_text(cell), small_cell) for cell in row[:ncols]])
                tbl = Table(tbl_matrix, colWidths=col_w, repeatRows=1)
                tbl.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1D4ED8")),
                    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#F8FAFC"), colors.white]),
                    ("GRID", (0, 0), (-1, -1), 0.45, colors.HexColor("#CBD5E1")),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("TOPPADDING", (0, 0), (-1, -1), 4),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                    ("LEFTPADDING", (0, 0), (-1, -1), 5),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ]))
                story.append(Spacer(1, 2 * mm))
                story.append(tbl)
                story.append(Spacer(1, 4 * mm))

    # ---------------- CODE EXAMPLES ----------------
    if spec.get("code_examples"):
        story.append(Paragraph("Annotated Code & Technical Implementations", h1_style))
        for c_idx, cex in enumerate(spec["code_examples"], start=1):
            story.append(Paragraph(f"Implementation {c_idx}: {_pdf_text(cex['title'])}", h2_style))
            if cex.get("explanation"):
                story.append(Paragraph(_pdf_text(cex["explanation"]), body_style))
            code_lines = "<br/>".join(_pdf_text(line).replace(" ", "&nbsp;") for line in cex["code"].splitlines())
            story.append(Paragraph(code_lines, code_style))
            if cex.get("complexity"):
                story.append(Paragraph(f"<b>Complexity & Notes:</b> {_pdf_text(cex['complexity'])}", body_style))

    # ---------------- SOLVED EXAMPLES ----------------
    if spec.get("solved_examples"):
        story.append(PageBreak())
        story.append(Paragraph("Worked Solved Examples (Step-by-Step)", h1_style))
        for ex_idx, ex in enumerate(spec["solved_examples"], start=1):
            block = [
                Paragraph(f"<b>Example {ex_idx}:</b> {_pdf_text(ex['problem'])}", h2_style),
                Paragraph(f"<b>Solution Strategy:</b> {_pdf_text(ex['solution'])}", body_style),
            ]
            if ex.get("answer"):
                block.append(Paragraph(f"<b>Verified Result:</b> {_pdf_text(ex['answer'])}", formula_style))
            story.append(KeepTogether(block))

    # ---------------- MISTAKES, SHORTCUTS & FORMULA SHEET ----------------
    if spec.get("common_mistakes") or spec.get("shortcuts_tips"):
        story.append(Paragraph("Common Mistakes, Speed Shortcuts & High-Yield Tips", h1_style))
        if spec.get("common_mistakes"):
            story.append(Paragraph("Frequently Observed Traps to Avoid", h2_style))
            for m in spec["common_mistakes"]:
                story.append(Paragraph(f"- {_pdf_text(m)}", bullet_style))
        if spec.get("shortcuts_tips"):
            story.append(Paragraph("Exam Shortcuts & Problem-Solving Techniques", h2_style))
            for s in spec["shortcuts_tips"]:
                story.append(Paragraph(f"- {_pdf_text(s)}", bullet_style))

    # ---------------- PRACTICE QUESTIONS & ANSWER KEY ----------------
    if spec.get("practice_questions"):
        story.append(PageBreak())
        story.append(Paragraph("Practice Question Set", h1_style))
        ans_rows = [[
            Paragraph("<b>Q#</b>", small_cell_hdr),
            Paragraph("<b>Correct Answer</b>", small_cell_hdr),
            Paragraph("<b>Key Concept & Reasoning</b>", small_cell_hdr),
        ]]
        for q_idx, pq in enumerate(spec["practice_questions"], start=1):
            opts = pq.get("options", [])
            opts_text = "   ".join(f"({chr(65 + j)}) {opt}" for j, opt in enumerate(opts))
            q_block = [
                Paragraph(f"<b>Q{q_idx}.</b> {_pdf_text(pq['question'])}", body_style),
                Paragraph(_pdf_text(opts_text), bullet_style),
                Spacer(1, 2 * mm),
            ]
            story.append(KeepTogether(q_block))
            ans_rows.append([
                Paragraph(str(q_idx), small_cell),
                Paragraph(_pdf_text(pq["answer"]), small_cell),
                Paragraph(_pdf_text(pq["explanation"]), small_cell),
            ])

        story.append(Spacer(1, 4 * mm))
        story.append(Paragraph("Verified Answer Key & Detailed Explanations", h1_style))
        ans_tbl = Table(ans_rows, colWidths=[14 * mm, 38 * mm, avail_w - 52 * mm], repeatRows=1)
        ans_tbl.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0F172A")),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#F8FAFC"), colors.white]),
            ("GRID", (0, 0), (-1, -1), 0.45, colors.HexColor("#CBD5E1")),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ]))
        story.append(ans_tbl)

    # ---------------- REVISION SUMMARY & REFERENCES ----------------
    story.append(Spacer(1, 5 * mm))
    story.append(Paragraph("Quick Revision Checklist", h1_style))
    for rev in spec.get("revision_summary", []):
        story.append(Paragraph(f"- {_pdf_text(rev)}", bullet_style))

    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph("Authoritative References & Version Metadata", h2_style))
    for ref in spec.get("references", []):
        story.append(Paragraph(f"- {_pdf_text(ref)}", bullet_style))
    story.append(Paragraph(
        f"Published by Testora Quiz Learning Hub (https://testoraquiz.com) | Version {version} | Last Reviewed: {last_rev}",
        small_cell,
    ))

    short_hdr = _pdf_text(spec["title"][:68])
    cat_hdr = _pdf_text(cat_disp[:36])

    def _draw_chrome(canvas, _doc):
        canvas.saveState()
        page_num = canvas.getPageNumber()
        # Top accent line
        canvas.setStrokeColor(colors.HexColor("#2563EB"))
        canvas.setLineWidth(1.5 if page_num == 1 else 0.7)
        canvas.line(18 * mm, A4[1] - 14 * mm, A4[0] - 18 * mm, A4[1] - 14 * mm)
        if page_num > 1:
            canvas.setFont("Helvetica", 7.8)
            canvas.setFillColor(colors.HexColor("#64748B"))
            canvas.drawString(18 * mm, A4[1] - 12 * mm, f"Testora Quiz | {cat_hdr}")
            canvas.drawRightString(A4[0] - 18 * mm, A4[1] - 12 * mm, short_hdr)
        # Footer
        canvas.setStrokeColor(colors.HexColor("#CBD5E1"))
        canvas.setLineWidth(0.5)
        canvas.line(18 * mm, 13 * mm, A4[0] - 18 * mm, 13 * mm)
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.HexColor("#64748B"))
        canvas.drawString(18 * mm, 8.5 * mm, f"Testora Quiz (https://testoraquiz.com)  |  v{version}  |  Reviewed {last_rev}")
        canvas.drawRightString(A4[0] - 18 * mm, 8.5 * mm, f"Page {page_num}")
        canvas.restoreState()

    doc.build(story, onFirstPage=_draw_chrome, onLaterPages=_draw_chrome)
    pdf_bytes = buf.getvalue()
    page_count = len(PdfReader(BytesIO(pdf_bytes)).pages)
    return pdf_bytes, page_count


def _shade_cell(cell, hex_color: str) -> None:
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def _shade_paragraph(paragraph, hex_color: str) -> None:
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{hex_color}"/>')
    paragraph._p.get_or_add_pPr().append(shd)


def _add_page_number_field(run) -> None:
    fld_char1 = OxmlElement("w:fldChar")
    fld_char1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    fld_char2 = OxmlElement("w:fldChar")
    fld_char2.set(qn("w:fldCharType"), "separate")
    fld_char3 = OxmlElement("w:fldChar")
    fld_char3.set(qn("w:fldCharType"), "end")
    run._r.extend([fld_char1, instr, fld_char2, fld_char3])


def render_study_note_docx(spec: Dict[str, Any]) -> bytes:
    """Renders an editable branded Word (.docx) document containing full study content."""
    doc = DocxDocument()
    for section in doc.sections:
        section.top_margin = Inches(0.85)
        section.bottom_margin = Inches(0.85)
        section.left_margin = Inches(0.85)
        section.right_margin = Inches(0.85)
        section.different_first_page_header_footer = True

        hdr_p = section.header.paragraphs[0]
        hdr_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r_hdr = hdr_p.add_run(f"Testora Quiz | {spec.get('category_display', 'Study Notes')} | {spec['title'][:55]}")
        r_hdr.font.size = Pt(8.5)
        r_hdr.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

        ftr_p = section.footer.paragraphs[0]
        ftr_p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r_ftr = ftr_p.add_run(f"https://testoraquiz.com   |   v{spec.get('version', '1.0')}   |   Page ")
        r_ftr.font.size = Pt(8.5)
        r_ftr.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
        r_pg = ftr_p.add_run()
        r_pg.font.size = Pt(8.5)
        r_pg.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
        _add_page_number_field(r_pg)

    normal_style = doc.styles["Normal"]
    normal_style.font.name = "Calibri"
    normal_style.font.size = Pt(10.5)
    normal_style.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    # ---------------- COVER PAGE ----------------
    if OFFICIAL_LOGO_PNG.exists():
        p_logo = doc.add_paragraph()
        p_logo.add_run().add_picture(str(OFFICIAL_LOGO_PNG), width=Inches(2.2))

    cat_disp = spec.get("category_display", "Study Material")
    subcat = spec.get("subcategory") or spec.get("subject") or "Core Module"
    exam_name = spec.get("exam_name") or spec.get("company_name") or "Competitive & Placement Prep"
    difficulty = spec.get("difficulty", "Intermediate")
    version = spec.get("version", "1.0")
    last_rev = spec.get("last_reviewed", "2026-12-05")

    p_badge = doc.add_paragraph()
    rb = p_badge.add_run(f"  {cat_disp.upper()}  |  {subcat}  |  {difficulty.upper()}  ")
    rb.bold = True
    rb.font.size = Pt(9.5)
    rb.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    _shade_paragraph(p_badge, "1D4ED8")

    p_title = doc.add_paragraph()
    rt = p_title.add_run(_docx_clean(spec["title"]))
    rt.bold = True
    rt.font.size = Pt(22)
    rt.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    p_desc = doc.add_paragraph(_docx_clean(spec["description"]))
    p_desc.paragraph_format.space_after = Pt(10)

    meta_tbl = doc.add_table(rows=6, cols=2)
    meta_tbl.style = "Table Grid"
    meta_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_entries = [
        ("Attribute", "Specification"),
        ("Target Examination / Audience", f"{exam_name} — {spec.get('target_audience', 'Students & Aspirants')}"),
        ("Subject & Topic", f"{spec.get('subject', subcat)} | {spec.get('topic', spec['title'])}"),
        ("Difficulty & File Formats", f"{difficulty} | Editable DOCX & Branded PDF"),
        ("Version & Last Reviewed", f"v{version} | Reviewed: {last_rev}"),
        ("Official Website", "https://testoraquiz.com"),
    ]
    for r_i, (k, v) in enumerate(meta_entries):
        row_cells = meta_tbl.rows[r_i].cells
        row_cells[0].text = k
        row_cells[1].text = v
        if r_i == 0:
            for c in row_cells:
                _shade_cell(c, "0F172A")
                for run in c.paragraphs[0].runs:
                    run.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        elif r_i % 2 == 1:
            for c in row_cells:
                _shade_cell(c, "F8FAFC")

    doc.add_heading("Learning Objectives", level=2)
    for obj in spec.get("learning_objectives", []):
        p_o = doc.add_paragraph(_docx_clean(obj), style="List Bullet")
        p_o.paragraph_format.space_after = Pt(2)

    p_ed = doc.add_paragraph()
    re_run = p_ed.add_run(
        spec.get(
            "editorial_note",
            "Editorial Standard: Original instructional notes created for Testora Quiz Learners. "
            "Verified official portals are cited cleanly; sample questions are practice exercises."
        )
    )
    re_run.font.size = Pt(9.5)
    re_run.font.color.rgb = RGBColor(0x7C, 0x2D, 0x12)
    _shade_paragraph(p_ed, "FFF7ED")

    doc.add_page_break()

    # ---------------- TOC & SCOPE ----------------
    h_toc = doc.add_heading("Table of Contents & Syllabus Scope", level=1)
    for r in h_toc.runs:
        r.font.color.rgb = RGBColor(0x1D, 0x4E, 0xD8)

    for idx, c in enumerate(spec.get("concepts", []), start=1):
        doc.add_paragraph(f"Module {idx}: {_docx_clean(c['heading'])}", style="List Bullet")

    if spec.get("prerequisites"):
        doc.add_paragraph(f"Prerequisites: {_docx_clean(spec['prerequisites'])}")
    if spec.get("syllabus_weightage"):
        doc.add_paragraph(f"Examination Relevance: {_docx_clean(spec['syllabus_weightage'])}")
    if spec.get("diagram_nodes"):
        p_diag = doc.add_paragraph()
        p_diag.add_run("Concept Flow: " + "  →  ".join(_docx_clean(n) for n in spec["diagram_nodes"])).bold = True
        _shade_paragraph(p_diag, "EFF6FF")

    # ---------------- CORE CONCEPTS ----------------
    h_core = doc.add_heading("Core Concepts, Definitions & Formulas", level=1)
    for r in h_core.runs:
        r.font.color.rgb = RGBColor(0x1D, 0x4E, 0xD8)

    for idx, sec in enumerate(spec.get("concepts", []), start=1):
        doc.add_heading(f"{idx}. {_docx_clean(sec['heading'])}", level=2)
        for para in sec.get("paragraphs", []):
            doc.add_paragraph(_docx_clean(para))
        if sec.get("summary"):
            doc.add_paragraph(_docx_clean(sec["summary"]))
        for pt in sec.get("points", []):
            doc.add_paragraph(_docx_clean(pt), style="List Bullet")
        for fml in sec.get("formulas", []):
            pf = doc.add_paragraph()
            rf = pf.add_run(_docx_clean(fml))
            rf.font.name = "Consolas"
            rf.bold = True
            rf.font.size = Pt(9.5)
            _shade_paragraph(pf, "EFF6FF")
        if sec.get("table"):
            t_data = sec["table"]
            headers = t_data.get("headers", [])
            rows = t_data.get("rows", [])
            if headers and rows:
                t_obj = doc.add_table(rows=1 + len(rows), cols=len(headers))
                t_obj.style = "Table Grid"
                for c_i, h in enumerate(headers):
                    cell = t_obj.rows[0].cells[c_i]
                    cell.text = _docx_clean(h)
                    _shade_cell(cell, "1D4ED8")
                    for run in cell.paragraphs[0].runs:
                        run.bold = True
                        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                for r_i, row in enumerate(rows, start=1):
                    for c_i in range(len(headers)):
                        val = row[c_i] if c_i < len(row) else ""
                        cell = t_obj.rows[r_i].cells[c_i]
                        cell.text = _docx_clean(val)
                        if r_i % 2 == 1:
                            _shade_cell(cell, "F8FAFC")

    # ---------------- CODE EXAMPLES ----------------
    if spec.get("code_examples"):
        h_code = doc.add_heading("Annotated Code & Implementations", level=1)
        for r in h_code.runs:
            r.font.color.rgb = RGBColor(0x1D, 0x4E, 0xD8)
        for idx, cex in enumerate(spec["code_examples"], start=1):
            doc.add_heading(f"Implementation {idx}: {_docx_clean(cex['title'])}", level=2)
            if cex.get("explanation"):
                doc.add_paragraph(_docx_clean(cex["explanation"]))
            pc = doc.add_paragraph()
            rc = pc.add_run(cex["code"])
            rc.font.name = "Consolas"
            rc.font.size = Pt(9)
            _shade_paragraph(pc, "F1F5F9")
            if cex.get("complexity"):
                doc.add_paragraph(f"Complexity & Notes: {_docx_clean(cex['complexity'])}")

    # ---------------- WORKED SOLVED EXAMPLES ----------------
    if spec.get("solved_examples"):
        doc.add_page_break()
        h_ex = doc.add_heading("Worked Solved Examples", level=1)
        for r in h_ex.runs:
            r.font.color.rgb = RGBColor(0x1D, 0x4E, 0xD8)
        for idx, ex in enumerate(spec["solved_examples"], start=1):
            doc.add_heading(f"Example {idx}: {_docx_clean(ex['problem'])}", level=3)
            doc.add_paragraph(f"Solution: {_docx_clean(ex['solution'])}")
            if ex.get("answer"):
                pa = doc.add_paragraph()
                ra = pa.add_run(f"Verified Result: {_docx_clean(ex['answer'])}")
                ra.bold = True
                _shade_paragraph(pa, "EFF6FF")

    # ---------------- MISTAKES & SHORTCUTS ----------------
    if spec.get("common_mistakes") or spec.get("shortcuts_tips"):
        h_ms = doc.add_heading("Common Mistakes & Speed Shortcuts", level=1)
        for r in h_ms.runs:
            r.font.color.rgb = RGBColor(0x1D, 0x4E, 0xD8)
        if spec.get("common_mistakes"):
            doc.add_heading("Common Traps to Avoid", level=2)
            for m in spec["common_mistakes"]:
                doc.add_paragraph(_docx_clean(m), style="List Bullet")
        if spec.get("shortcuts_tips"):
            doc.add_heading("Exam Shortcuts & Speed Techniques", level=2)
            for s in spec["shortcuts_tips"]:
                doc.add_paragraph(_docx_clean(s), style="List Bullet")

    # ---------------- PRACTICE QUESTIONS & ANSWER KEY ----------------
    if spec.get("practice_questions"):
        doc.add_page_break()
        h_pq = doc.add_heading("Practice Question Set", level=1)
        for r in h_pq.runs:
            r.font.color.rgb = RGBColor(0x1D, 0x4E, 0xD8)
        for q_i, pq in enumerate(spec["practice_questions"], start=1):
            p_q = doc.add_paragraph()
            rq = p_q.add_run(f"Q{q_i}. {_docx_clean(pq['question'])}")
            rq.bold = True
            opts_line = "   ".join(f"({chr(65 + j)}) {opt}" for j, opt in enumerate(pq.get("options", [])))
            doc.add_paragraph(opts_line)

        doc.add_heading("Verified Answer Key & Explanations", level=1)
        a_tbl = doc.add_table(rows=1 + len(spec["practice_questions"]), cols=3)
        a_tbl.style = "Table Grid"
        for c_i, h in enumerate(["Q#", "Correct Answer", "Detailed Explanation"]):
            cell = a_tbl.rows[0].cells[c_i]
            cell.text = h
            _shade_cell(cell, "0F172A")
            for run in cell.paragraphs[0].runs:
                run.bold = True
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        for q_i, pq in enumerate(spec["practice_questions"], start=1):
            row = a_tbl.rows[q_i].cells
            row[0].text = str(q_i)
            row[1].text = _docx_clean(pq["answer"])
            row[2].text = _docx_clean(pq["explanation"])

    # ---------------- REVISION & REFERENCES ----------------
    h_rev = doc.add_heading("Quick Revision Checklist & Official References", level=1)
    for r in h_rev.runs:
        r.font.color.rgb = RGBColor(0x1D, 0x4E, 0xD8)
    for rev in spec.get("revision_summary", []):
        doc.add_paragraph(_docx_clean(rev), style="List Bullet")
    doc.add_heading("References & Verification Metadata", level=2)
    for ref in spec.get("references", []):
        doc.add_paragraph(_docx_clean(ref), style="List Bullet")
    doc.add_paragraph(f"Published by Testora Quiz (https://testoraquiz.com) | Version {version} | Last Reviewed: {last_rev}")

    out = BytesIO()
    doc.save(out)
    return out.getvalue()


def generate_and_validate_note_files(spec: Dict[str, Any], out_dir: Path) -> Dict[str, Any]:
    """Generates both PDF and DOCX for a single study note, verifies integrity, returns metadata."""
    out_dir.mkdir(parents=True, exist_ok=True)
    slug = spec["slug"]
    pdf_name = f"{slug}.pdf"
    docx_name = f"{slug}.docx"
    pdf_path = out_dir / pdf_name
    docx_path = out_dir / docx_name

    pdf_bytes, page_count = render_study_note_pdf(spec)
    docx_bytes = render_study_note_docx(spec)

    if not pdf_bytes.startswith(b"%PDF-") or page_count < 3:
        raise ValueError(f"Generated PDF invalid or too short for {slug}: pages={page_count}")

    # Validate DOCX opens cleanly
    loaded_docx = DocxDocument(BytesIO(docx_bytes))
    if len(loaded_docx.paragraphs) < 10:
        raise ValueError(f"Generated DOCX invalid/empty for {slug}")

    pdf_path.write_bytes(pdf_bytes)
    docx_path.write_bytes(docx_bytes)

    pdf_sha = hashlib.sha256(pdf_bytes).hexdigest()
    docx_sha = hashlib.sha256(docx_bytes).hexdigest()

    return {
        "content_id": spec.get("content_id") or slug,
        "slug": slug,
        "title": spec["title"],
        "category": spec["category"],
        "category_display": spec["category_display"],
        "subcategory": spec.get("subcategory") or spec.get("subject"),
        "exam_name": spec.get("exam_name"),
        "company_name": spec.get("company_name"),
        "subject": spec.get("subject"),
        "topic": spec.get("topic"),
        "difficulty": spec.get("difficulty", "Intermediate"),
        "description": spec["description"],
        "pdf_filename": pdf_name,
        "docx_filename": docx_name,
        "pdf_size_bytes": len(pdf_bytes),
        "docx_size_bytes": len(docx_bytes),
        "pdf_sha256": pdf_sha,
        "docx_sha256": docx_sha,
        "page_count": page_count,
        "version": spec.get("version", "1.0"),
        "last_reviewed": spec.get("last_reviewed", "2026-12-05"),
        "references": spec.get("references", []),
        "is_paid": bool(spec.get("is_paid", False)),
        "credit_cost": int(spec.get("credit_cost", 0)) if spec.get("is_paid", False) else 0,
        "badge_text": spec.get("badge_text") or ("PREMIUM" if spec.get("is_paid") else "FREE"),
        "badge_color": spec.get("badge_color") or ("purple" if spec.get("is_paid") else "green"),
        "display_order": int(spec.get("display_order", 100)),
    }


def render_question_bank_set_pdf(set_spec: Dict[str, Any], questions: List[Dict[str, Any]]) -> Tuple[bytes, int]:
    """
    Renders a branded Question Bank Set PDF adhering strictly to Section 6 specs:
    Cover Page -> Instructions -> Full Questions (no inline spoilers) -> PageBreak ->
    Separate Answer Key Table -> Detailed Solutions & Formulas -> Revision & References.
    """
    buf = BytesIO()
    doc = SimpleDocTemplate(
        buf,
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=20 * mm,
        bottomMargin=18 * mm,
        title=str(set_spec["title"])[:120],
        author="Testora Quiz Question Bank Editorial",
    )

    styles = getSampleStyleSheet()
    cover_title = ParagraphStyle(
        "QBCoverTitle", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=21,
        leading=26, textColor=colors.HexColor("#0F172A"), alignment=TA_LEFT, spaceAfter=8
    )
    h1_style = ParagraphStyle(
        "QBH1", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=13.5,
        leading=17, textColor=colors.HexColor("#1D4ED8"), spaceBefore=8, spaceAfter=6
    )
    h2_style = ParagraphStyle(
        "QBH2", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=11,
        leading=14, textColor=colors.HexColor("#0F172A"), spaceBefore=6, spaceAfter=4
    )
    body_style = ParagraphStyle(
        "QBBody", parent=styles["Normal"], fontName="Helvetica", fontSize=9.4,
        leading=13.6, textColor=colors.HexColor("#1E293B"), spaceAfter=4
    )
    opt_style = ParagraphStyle(
        "QBOpt", parent=body_style, leftIndent=12, spaceAfter=2.5
    )
    small_cell = ParagraphStyle(
        "QBCell", parent=styles["Normal"], fontName="Helvetica", fontSize=8.4,
        leading=11.2, textColor=colors.HexColor("#1E293B")
    )
    small_hdr = ParagraphStyle("QBHdr", parent=small_cell, fontName="Helvetica-Bold", textColor=colors.white)

    story: List[Any] = []
    avail_w = A4[0] - 36 * mm
    cat_disp = set_spec.get("category_display", "Question Bank")
    exam_disp = set_spec.get("exam_name") or set_spec.get("company_name") or cat_disp
    version = set_spec.get("version", "1.0")
    last_rev = set_spec.get("last_reviewed", "2026-12-05")

    if OFFICIAL_LOGO_PNG.exists():
        logo = RLImage(str(OFFICIAL_LOGO_PNG), width=56 * mm, height=17.1 * mm)
        logo.hAlign = "LEFT"
        story.append(logo)
        story.append(Spacer(1, 5 * mm))

    pill = Table(
        [[Paragraph(f"<b>QUESTION BANK SET</b>  |  {_pdf_text(cat_disp.upper())}  |  <b>{len(questions)} VALIDATED QUESTIONS</b>", small_hdr)]],
        colWidths=[avail_w],
    )
    pill.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#0F172A")),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(pill)
    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph(_pdf_text(set_spec["title"]), cover_title))
    story.append(Paragraph(_pdf_text(set_spec["description"]), body_style))
    story.append(Spacer(1, 4 * mm))

    meta_tbl = Table([
        [Paragraph("<b>Property</b>", small_hdr), Paragraph("<b>Question Bank Details</b>", small_hdr)],
        [Paragraph("Category & Subject", small_cell), Paragraph(_pdf_text(f"{cat_disp} | {set_spec.get('subject', '')}"), small_cell)],
        [Paragraph("Target Exam / Company", small_cell), Paragraph(_pdf_text(exam_disp), small_cell)],
        [Paragraph("Total Questions & Difficulty", small_cell), Paragraph(_pdf_text(f"{len(questions)} Questions | {set_spec.get('difficulty', 'Mixed')}"), small_cell)],
        [Paragraph("Version & Verification Date", small_cell), Paragraph(_pdf_text(f"v{version} | Reviewed {last_rev} | https://testoraquiz.com"), small_cell)],
    ], colWidths=[56 * mm, avail_w - 56 * mm])
    meta_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1D4ED8")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#F8FAFC"), colors.white]),
        ("GRID", (0, 0), (-1, -1), 0.45, colors.HexColor("#CBD5E1")),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(meta_tbl)
    story.append(Spacer(1, 6 * mm))

    story.append(Paragraph("Candidate Practice Instructions", h2_style))
    instructions = [
        f"1. Attempt all {len(questions)} questions independently under timed conditions (~60 seconds per question) before inspecting the Answer Key section.",
        "2. Each MCQ carries one verified single correct option unless marked otherwise.",
        "3. The complete Answer Key and Step-by-Step Solutions begin separately after Question #{} so learners can self-evaluate cleanly.".format(len(questions)),
        "4. Illustrative placement/competitive practice sets support conceptual preparation and are not claimed as official leaked papers."
    ]
    for line in instructions:
        story.append(Paragraph(_pdf_text(line), body_style))
    story.append(PageBreak())

    # ---------------- QUESTIONS SECTION (NO ANSWERS SHOWN INLINE) ----------------
    story.append(Paragraph(f"Practice Questions (1 to {len(questions)})", h1_style))
    key_rows = [[
        Paragraph("<b>Q#</b>", small_hdr),
        Paragraph("<b>Key</b>", small_hdr),
        Paragraph("<b>Correct Option Text</b>", small_hdr),
        Paragraph("<b>Topic & Difficulty</b>", small_hdr),
    ]]
    for idx, q in enumerate(questions, start=1):
        opts = q.get("options", [])
        diff = str(q.get("difficulty", "Medium")).title()
        topic = q.get("topic") or set_spec.get("topic", "General")
        block = [
            Paragraph(f"<b>Q{idx}. [{_pdf_text(topic)} | {_pdf_text(diff)}]</b> {_pdf_text(q['question_text'])}", body_style),
        ]
        ans_letter = "?"
        for j, opt in enumerate(opts):
            letter = chr(65 + j)
            if str(opt).strip() == str(q["correct_answer"]).strip():
                ans_letter = letter
            block.append(Paragraph(f"({letter}) {_pdf_text(opt)}", opt_style))
        block.append(Spacer(1, 2.5 * mm))
        story.append(KeepTogether(block))
        key_rows.append([
            Paragraph(str(idx), small_cell),
            Paragraph(f"<b>{ans_letter}</b>", small_cell),
            Paragraph(_pdf_text(q["correct_answer"]), small_cell),
            Paragraph(_pdf_text(f"{topic} ({diff})"), small_cell),
        ])

    # ---------------- SEPARATE ANSWER KEY ----------------
    story.append(PageBreak())
    story.append(Paragraph("Separate Verified Answer Key", h1_style))
    key_tbl = Table(key_rows, colWidths=[14 * mm, 16 * mm, 76 * mm, avail_w - 106 * mm], repeatRows=1)
    key_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0F172A")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#F8FAFC"), colors.white]),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 3.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 4.5),
    ]))
    story.append(key_tbl)

    # ---------------- DETAILED SOLUTIONS & FORMULAS ----------------
    story.append(PageBreak())
    story.append(Paragraph("Detailed Step-by-Step Solutions & Concepts", h1_style))
    for idx, q in enumerate(questions, start=1):
        formula_str = f" | Concept/Formula: {q['formula']}" if q.get("formula") else ""
        sol_block = [
            Paragraph(
                f"<b>Sol {idx}: Ans = {_pdf_text(q['correct_answer'])}</b>{_pdf_text(formula_str)}",
                body_style,
            ),
            Paragraph(_pdf_text(q["explanation"]), opt_style),
        ]
        story.append(KeepTogether(sol_block))

    # ---------------- REVISION & REFERENCES ----------------
    story.append(Spacer(1, 5 * mm))
    story.append(Paragraph("Key Formulas, Revision Points & References", h1_style))
    for pt in set_spec.get("revision_points", [
        f"Re-attempt missed questions within 48 hours focusing strictly on the underlying concept tag.",
        f"Cross-verify unit consistency and boundary limits before locking answers."
    ]):
        story.append(Paragraph(f"- {_pdf_text(pt)}", opt_style))
    for ref in set_spec.get("references", ["Testora Quiz Academic Bank - https://testoraquiz.com"]):
        story.append(Paragraph(f"- {_pdf_text(ref)}", opt_style))

    short_hdr = _pdf_text(set_spec["title"][:68])
    cat_hdr = _pdf_text(cat_disp[:34])

    def _draw_qb_chrome(canvas, _doc):
        canvas.saveState()
        pg = canvas.getPageNumber()
        canvas.setStrokeColor(colors.HexColor("#2563EB"))
        canvas.setLineWidth(1.4 if pg == 1 else 0.7)
        canvas.line(18 * mm, A4[1] - 14 * mm, A4[0] - 18 * mm, A4[1] - 14 * mm)
        if pg > 1:
            canvas.setFont("Helvetica", 7.8)
            canvas.setFillColor(colors.HexColor("#64748B"))
            canvas.drawString(18 * mm, A4[1] - 12 * mm, f"Testora Quiz QB | {cat_hdr}")
            canvas.drawRightString(A4[0] - 18 * mm, A4[1] - 12 * mm, short_hdr)
        canvas.setStrokeColor(colors.HexColor("#CBD5E1"))
        canvas.setLineWidth(0.5)
        canvas.line(18 * mm, 13 * mm, A4[0] - 18 * mm, 13 * mm)
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.HexColor("#64748B"))
        canvas.drawString(18 * mm, 8.5 * mm, f"Testora Quiz (https://testoraquiz.com)  |  v{version}  |  Reviewed {last_rev}")
        canvas.drawRightString(A4[0] - 18 * mm, 8.5 * mm, f"Page {pg}")
        canvas.restoreState()

    doc.build(story, onFirstPage=_draw_qb_chrome, onLaterPages=_draw_qb_chrome)
    pdf_bytes = buf.getvalue()
    page_count = len(PdfReader(BytesIO(pdf_bytes)).pages)
    return pdf_bytes, page_count


def render_question_bank_set_docx(set_spec: Dict[str, Any], questions: List[Dict[str, Any]]) -> bytes:
    """Renders an editable Microsoft Word (.docx) file for a 50-question Question Bank Set."""
    doc = DocxDocument()
    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)
        section.different_first_page_header_footer = True
        hp = section.header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        rh = hp.add_run(f"Testora Quiz QB | {set_spec['title'][:58]}")
        rh.font.size = Pt(8.5)
        rh.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
        fp = section.footer.paragraphs[0]
        rf = fp.add_run(f"https://testoraquiz.com | v{set_spec.get('version', '1.0')} | Page ")
        rf.font.size = Pt(8.5)
        rf.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
        rp = fp.add_run()
        rp.font.size = Pt(8.5)
        rp.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
        _add_page_number_field(rp)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)

    if OFFICIAL_LOGO_PNG.exists():
        doc.add_paragraph().add_run().add_picture(str(OFFICIAL_LOGO_PNG), width=Inches(2.1))

    cat_disp = set_spec.get("category_display", "Question Bank")
    exam_disp = set_spec.get("exam_name") or set_spec.get("company_name") or cat_disp
    last_rev = set_spec.get("last_reviewed", "2026-12-05")
    version = set_spec.get("version", "1.0")

    pb = doc.add_paragraph()
    rb = pb.add_run(f"  QUESTION BANK SET  |  {cat_disp.upper()}  |  {len(questions)} QUESTIONS  ")
    rb.bold = True
    rb.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    _shade_paragraph(pb, "0F172A")

    pt = doc.add_paragraph()
    rt = pt.add_run(_docx_clean(set_spec["title"]))
    rt.bold = True
    rt.font.size = Pt(20)
    rt.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    doc.add_paragraph(_docx_clean(set_spec["description"]))

    mtbl = doc.add_table(rows=5, cols=2)
    mtbl.style = "Table Grid"
    for r_i, (k, v) in enumerate([
        ("Property", "Question Bank Specification"),
        ("Category & Subject", f"{cat_disp} | {set_spec.get('subject', '')}"),
        ("Target Exam / Company", exam_disp),
        ("Questions & Difficulty", f"{len(questions)} Verified Questions | {set_spec.get('difficulty', 'Mixed')}"),
        ("Version & Reviewed", f"v{version} | Reviewed {last_rev} | https://testoraquiz.com"),
    ]):
        row = mtbl.rows[r_i].cells
        row[0].text = k
        row[1].text = _docx_clean(v)
        if r_i == 0:
            for c in row:
                _shade_cell(c, "1D4ED8")
                for run in c.paragraphs[0].runs:
                    run.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    doc.add_heading("Instructions", level=2)
    doc.add_paragraph(f"Attempt all {len(questions)} questions independently first. Answer Key and Step-by-Step Solutions follow separately at the end.")
    doc.add_page_break()

    hq = doc.add_heading(f"Practice Questions (1 to {len(questions)})", level=1)
    for r in hq.runs:
        r.font.color.rgb = RGBColor(0x1D, 0x4E, 0xD8)

    key_entries = []
    for idx, q in enumerate(questions, start=1):
        opts = q.get("options", [])
        diff = str(q.get("difficulty", "Medium")).title()
        topic = q.get("topic") or set_spec.get("topic", "General")
        pq = doc.add_paragraph()
        rq = pq.add_run(f"Q{idx}. [{topic} | {diff}] {_docx_clean(q['question_text'])}")
        rq.bold = True
        ans_letter = "?"
        for j, opt in enumerate(opts):
            letter = chr(65 + j)
            if str(opt).strip() == str(q["correct_answer"]).strip():
                ans_letter = letter
            doc.add_paragraph(f"   ({letter}) {_docx_clean(opt)}")
        key_entries.append((str(idx), ans_letter, _docx_clean(q["correct_answer"]), f"{topic} ({diff})"))

    doc.add_page_break()
    hk = doc.add_heading("Separate Verified Answer Key", level=1)
    for r in hk.runs:
        r.font.color.rgb = RGBColor(0x1D, 0x4E, 0xD8)

    ktbl = doc.add_table(rows=1 + len(key_entries), cols=4)
    ktbl.style = "Table Grid"
    for c_i, h in enumerate(["Q#", "Key", "Correct Option Text", "Topic & Difficulty"]):
        cell = ktbl.rows[0].cells[c_i]
        cell.text = h
        _shade_cell(cell, "0F172A")
        for run in cell.paragraphs[0].runs:
            run.bold = True
            run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    for r_i, vals in enumerate(key_entries, start=1):
        for c_i, val in enumerate(vals):
            ktbl.rows[r_i].cells[c_i].text = val

    doc.add_page_break()
    hs = doc.add_heading("Detailed Solutions, Concepts & References", level=1)
    for r in hs.runs:
        r.font.color.rgb = RGBColor(0x1D, 0x4E, 0xD8)
    for idx, q in enumerate(questions, start=1):
        ps = doc.add_paragraph()
        f_txt = f" | Concept/Formula: {q['formula']}" if q.get("formula") else ""
        rs = ps.add_run(f"Sol {idx}: Ans = {_docx_clean(q['correct_answer'])}{f_txt}")
        rs.bold = True
        doc.add_paragraph(_docx_clean(q["explanation"]))

    doc.add_heading("Revision Points & References", level=2)
    for ref in set_spec.get("references", ["Testora Quiz Academic Bank - https://testoraquiz.com"]):
        doc.add_paragraph(_docx_clean(ref), style="List Bullet")

    out = BytesIO()
    doc.save(out)
    return out.getvalue()


def generate_and_validate_qb_set_files(
    set_spec: Dict[str, Any], questions: List[Dict[str, Any]], out_dir: Path
) -> Dict[str, Any]:
    """Builds and validates PDF + DOCX documents for one complete Question Bank Set."""
    out_dir.mkdir(parents=True, exist_ok=True)
    slug = set_spec["slug"]
    pdf_name = f"{slug}.pdf"
    docx_name = f"{slug}.docx"

    pdf_bytes, page_count = render_question_bank_set_pdf(set_spec, questions)
    docx_bytes = render_question_bank_set_docx(set_spec, questions)

    if not pdf_bytes.startswith(b"%PDF-") or page_count < 4:
        raise ValueError(f"Generated QB Set PDF invalid or short for {slug}: pages={page_count}")
    if len(DocxDocument(BytesIO(docx_bytes)).paragraphs) < 20:
        raise ValueError(f"Generated QB Set DOCX invalid/empty for {slug}")

    (out_dir / pdf_name).write_bytes(pdf_bytes)
    (out_dir / docx_name).write_bytes(docx_bytes)

    return {
        "slug": slug,
        "title": set_spec["title"],
        "description": set_spec["description"],
        "category": set_spec["category"],
        "category_display": set_spec["category_display"],
        "subcategory": set_spec.get("subcategory") or set_spec.get("subject"),
        "exam_name": set_spec.get("exam_name"),
        "company_name": set_spec.get("company_name"),
        "subject": set_spec.get("subject"),
        "topic": set_spec.get("topic"),
        "difficulty": set_spec.get("difficulty", "Mixed"),
        "total_questions": len(questions),
        "pdf_filename": pdf_name,
        "docx_filename": docx_name,
        "pdf_size_bytes": len(pdf_bytes),
        "docx_size_bytes": len(docx_bytes),
        "pdf_sha256": hashlib.sha256(pdf_bytes).hexdigest(),
        "docx_sha256": hashlib.sha256(docx_bytes).hexdigest(),
        "pages_count": page_count,
        "version": set_spec.get("version", "1.0"),
        "last_reviewed": set_spec.get("last_reviewed", "2026-12-05"),
        "references": set_spec.get("references", []),
        "display_order": int(set_spec.get("display_order", 100)),
    }
