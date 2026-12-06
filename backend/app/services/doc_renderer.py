"""
Testora Quiz Dual-Format Educational Document Renderer (PDF + Editable Word DOCX).
Generates publication-grade branded documents from structured note specifications,
embedding the official Testora Quiz brand logo, metadata cover page, TOC,
conceptual explanations, definition matrices, flow diagrams, worked examples,
code blocks, practice MCQs, answer keys, explanations, revision summary, and references.
"""
from __future__ import annotations

import hashlib
import re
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
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    Image as RLImage,
    KeepTogether,
    PageBreak,
    PageTemplate,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

BRAND_DIR = Path(__file__).resolve().parent.parent / "static" / "brand"
FONTS_DIR = Path(__file__).resolve().parent.parent / "static" / "fonts"
OFFICIAL_LOGO_PNG = BRAND_DIR / "testora_logo.png"
OFFICIAL_ICON_PNG = BRAND_DIR / "testora_icon.png"

_FONTS_REGISTERED = False
_FONT_SANS = "Helvetica"
_FONT_SANS_BOLD = "Helvetica-Bold"
_FONT_SANS_ITALIC = "Helvetica-Oblique"
_FONT_SERIF_BOLD = "Times-Bold"
_FONT_MONO = "Courier"
_FONT_MONO_BOLD = "Courier-Bold"


def _ensure_fonts_registered() -> Tuple[str, str, str, str, str, str]:
    global _FONTS_REGISTERED, _FONT_SANS, _FONT_SANS_BOLD, _FONT_SANS_ITALIC, _FONT_SERIF_BOLD, _FONT_MONO, _FONT_MONO_BOLD
    if _FONTS_REGISTERED:
        return _FONT_SANS, _FONT_SANS_BOLD, _FONT_SANS_ITALIC, _FONT_SERIF_BOLD, _FONT_MONO, _FONT_MONO_BOLD

    req_files = {
        "DVSans": FONTS_DIR / "DejaVuSans.ttf",
        "DVSans-Bold": FONTS_DIR / "DejaVuSans-Bold.ttf",
        "DVSans-Oblique": FONTS_DIR / "DejaVuSans-Oblique.ttf",
        "DVSerif": FONTS_DIR / "DejaVuSerif.ttf",
        "DVSerif-Bold": FONTS_DIR / "DejaVuSerif-Bold.ttf",
        "DVMono": FONTS_DIR / "DejaVuSansMono.ttf",
        "DVMono-Bold": FONTS_DIR / "DejaVuSansMono-Bold.ttf",
    }
    if all(p.is_file() for p in req_files.values()):
        for name, path in req_files.items():
            if name not in pdfmetrics.getRegisteredFontNames():
                pdfmetrics.registerFont(TTFont(name, str(path)))
        pdfmetrics.registerFontFamily(
            "DVSans",
            normal="DVSans",
            bold="DVSans-Bold",
            italic="DVSans-Oblique",
            boldItalic="DVSans-Bold",
        )
        pdfmetrics.registerFontFamily(
            "DVSerif",
            normal="DVSerif",
            bold="DVSerif-Bold",
            italic="DVSerif",
            boldItalic="DVSerif-Bold",
        )
        pdfmetrics.registerFontFamily(
            "DVMono",
            normal="DVMono",
            bold="DVMono-Bold",
            italic="DVMono",
            boldItalic="DVMono-Bold",
        )
        _FONT_SANS = "DVSans"
        _FONT_SANS_BOLD = "DVSans-Bold"
        _FONT_SANS_ITALIC = "DVSans-Oblique"
        _FONT_SERIF_BOLD = "DVSerif-Bold"
        _FONT_MONO = "DVMono"
        _FONT_MONO_BOLD = "DVMono-Bold"
    _FONTS_REGISTERED = True
    return _FONT_SANS, _FONT_SANS_BOLD, _FONT_SANS_ITALIC, _FONT_SERIF_BOLD, _FONT_MONO, _FONT_MONO_BOLD


# Legacy ASCII fallback kept exclusively for Question Bank PDFs (Helvetica-encoded)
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


def _math_pretty(val: Any, for_code: bool = False) -> str:
    """Normalizes ASCII shorthand & removes raw markdown backticks into crisp textbook Unicode notation."""
    s = str(val or "")
    if for_code:
        return s
    s = s.replace("`", "")
    s = s.replace("<=>", "\u21d4").replace("=>", "\u21d2").replace("->", "\u2192").replace("<-", "\u2190")
    s = s.replace(">=", "\u2265").replace("<=", "\u2264").replace("!=", "\u2260").replace("~=", "\u2248").replace("+/-", "\u00b1")
    s = re.sub(r"sqrt\s*\(", "\u221a(", s)
    s = re.sub(r"([A-Za-z0-9\)\]])\^2(?![0-9])", "\\1\u00b2", s)
    s = re.sub(r"([A-Za-z0-9\)\]])\^3(?![0-9])", "\\1\u00b3", s)
    s = s.replace(" -- ", " \u2014 ").replace("--", "\u2014")
    return s


def _rich_pdf_text(val: Any, for_code: bool = False) -> str:
    """XML-escapes rich Unicode text for ReportLab DejaVu Paragraphs."""
    return _xml_escape(_math_pretty(val, for_code=for_code))


def _plain_text(val: Any) -> str:
    """Plain unescaped string safe for PDF canvas headers, footers, and bookmarks."""
    return _math_pretty(str(val or "").replace("\n", " ").strip())


def _docx_clean(val: Any, for_code: bool = False) -> str:
    return _math_pretty(str(val or "").strip(), for_code=for_code)


def _build_flow_diagram(nodes: List[str], title: str = "Concept Flow") -> Drawing:
    """Renders a clean crisp conceptual pipeline diagram for PDF with Unicode typography."""
    _, font_bold, _, _, _, _ = _ensure_fonts_registered()
    nodes = [_plain_text(n)[:28] for n in (nodes or [])[:5]]
    width = 168 * mm
    height = 33 * mm
    d = Drawing(width, height)
    if not nodes:
        return d

    d.add(String(0, height - 6 * mm, f"Conceptual Workflow: {_plain_text(title)}"[:72], fontName=font_bold, fontSize=9.2, fillColor=colors.HexColor("#1E3A8A")))
    count = len(nodes)
    gap = 5.5 * mm
    box_w = (width - (count - 1) * gap) / count
    box_h = 15.5 * mm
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
                rx=3.5,
                ry=3.5,
                fillColor=colors.HexColor(palette[i % len(palette)]),
                strokeColor=colors.HexColor(borders[i % len(borders)]),
                strokeWidth=1.15,
            )
        )
        words = label.split()
        mid = max(1, len(words) // 2)
        if len(label) > 14 and len(words) > 1:
            l1 = " ".join(words[:mid])
            l2 = " ".join(words[mid:])
            d.add(String(x + box_w / 2.0, y + 9.2 * mm, l1, fontName=font_bold, fontSize=7.1, fillColor=colors.HexColor("#0F172A"), textAnchor="middle"))
            d.add(String(x + box_w / 2.0, y + 4.0 * mm, l2, fontName=font_bold, fontSize=7.1, fillColor=colors.HexColor("#0F172A"), textAnchor="middle"))
        else:
            d.add(String(x + box_w / 2.0, y + 6.2 * mm, label, fontName=font_bold, fontSize=7.3, fillColor=colors.HexColor("#0F172A"), textAnchor="middle"))

        if i < count - 1:
            ax1 = x + box_w + 0.8 * mm
            ax2 = x + box_w + gap - 0.8 * mm
            ay = y + box_h / 2.0
            d.add(Line(ax1, ay, ax2, ay, strokeColor=colors.HexColor("#475569"), strokeWidth=1.2))
            d.add(Polygon([ax2 - 1.8 * mm, ay + 1.3 * mm, ax2, ay, ax2 - 1.8 * mm, ay - 1.3 * mm], fillColor=colors.HexColor("#475569"), strokeWidth=0))

    return d


class _BookDocTemplate(BaseDocTemplate):
    """Two-pass ReportLab DocTemplate capturing exact flowable page numbers & PDF outline bookmarks."""

    def __init__(self, filename, **kw):
        self.toc_entries: List[Tuple[int, str, str, int]] = []
        super().__init__(filename, **kw)

    def afterFlowable(self, flowable):
        meta = getattr(flowable, "_toc_entry", None)
        if meta:
            level, sec_num, label, key = meta
            self.toc_entries.append((level, sec_num, label, self.page))
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(f"{sec_num}  {label}".strip(), key, level=level, closed=(level > 0))


def _mark_toc(flowable: Any, level: int, sec_num: str, label: str, key: str) -> Any:
    flowable._toc_entry = (level, sec_num, _plain_text(label), key)
    return flowable


def render_study_note_pdf(spec: Dict[str, Any]) -> Tuple[bytes, int]:
    """
    Renders a publisher-grade, multi-pass Testora Quiz Study Compendium PDF with:
    Cover Page -> Two-Pass Exact Page-Numbered Table of Contents (Index) & Outline Bookmarks ->
    Conceptual Diagram & Exam Blueprint -> Deep Multi-Chapter Theory & Derivations ->
    Theorems / Formulas / Tables / Code -> Graded Worked Numericals -> Traps & Shortcuts ->
    End-of-Chapter Practice Set -> Separated Answer Key & Complete Solutions -> Topical Index.
    """
    font_sans, font_bold, font_italic, font_serif_bold, font_mono, font_mono_bold = _ensure_fonts_registered()

    styles = getSampleStyleSheet()
    cover_title = ParagraphStyle(
        "BookCoverTitle", parent=styles["Title"], fontName=font_serif_bold, fontSize=22,
        leading=28, textColor=colors.HexColor("#0F172A"), alignment=TA_LEFT, spaceAfter=8
    )
    cover_sub = ParagraphStyle(
        "BookCoverSub", parent=styles["Normal"], fontName=font_sans, fontSize=10.8,
        leading=16, textColor=colors.HexColor("#334155"), spaceAfter=12
    )
    h1_style = ParagraphStyle(
        "BookH1", parent=styles["Heading1"], fontName=font_serif_bold, fontSize=14.2,
        leading=19, textColor=colors.HexColor("#1E3A8A"), spaceBefore=10, spaceAfter=6, keepWithNext=True
    )
    h2_style = ParagraphStyle(
        "BookH2", parent=styles["Heading2"], fontName=font_bold, fontSize=11.4,
        leading=15.5, textColor=colors.HexColor("#0F172A"), spaceBefore=8, spaceAfter=4, keepWithNext=True
    )
    h3_style = ParagraphStyle(
        "BookH3", parent=styles["Heading3"], fontName=font_bold, fontSize=10.2,
        leading=14, textColor=colors.HexColor("#1D4ED8"), spaceBefore=6, spaceAfter=3, keepWithNext=True
    )
    body_style = ParagraphStyle(
        "BookBody", parent=styles["Normal"], fontName=font_sans, fontSize=9.7,
        leading=15.0, textColor=colors.HexColor("#1E293B"), alignment=TA_JUSTIFY, spaceAfter=6
    )
    body_left = ParagraphStyle("BookBodyLeft", parent=body_style, alignment=TA_LEFT)
    bullet_style = ParagraphStyle(
        "BookBullet", parent=body_left, leftIndent=14, firstLineIndent=-8, spaceAfter=4
    )
    formula_style = ParagraphStyle(
        "BookFormula", parent=styles["Normal"], fontName=font_mono_bold, fontSize=9.1,
        leading=13.5, textColor=colors.HexColor("#0F172A")
    )
    code_style = ParagraphStyle(
        "BookCode", parent=styles["Normal"], fontName=font_mono, fontSize=8.3,
        leading=12.0, textColor=colors.HexColor("#0F172A"), backColor=colors.HexColor("#F8FAFC"),
        borderPadding=8, leftIndent=6, rightIndent=6, spaceBefore=3, spaceAfter=6
    )
    callout_text = ParagraphStyle(
        "BookCalloutText", parent=body_left, fontSize=9.4, leading=14.2, spaceAfter=2
    )
    small_cell = ParagraphStyle(
        "BookCell", parent=styles["Normal"], fontName=font_sans, fontSize=8.5,
        leading=11.8, textColor=colors.HexColor("#1E293B")
    )
    small_cell_hdr = ParagraphStyle(
        "BookCellHdr", parent=small_cell, fontName=font_bold, textColor=colors.white
    )
    toc_lvl0 = ParagraphStyle("BookToc0", parent=styles["Normal"], fontName=font_bold, fontSize=9.3, leading=13, textColor=colors.HexColor("#0F172A"))
    toc_lvl1 = ParagraphStyle("BookToc1", parent=styles["Normal"], fontName=font_sans, fontSize=8.8, leading=12.2, leftIndent=10, textColor=colors.HexColor("#334155"))
    toc_pg_style = ParagraphStyle("BookTocPg", parent=styles["Normal"], fontName=font_bold, fontSize=8.8, leading=12.5, alignment=TA_RIGHT, textColor=colors.HexColor("#1D4ED8"))

    avail_w = A4[0] - 36 * mm
    cat_disp = spec.get("category_display", "Study Material")
    subcat = spec.get("subcategory") or spec.get("subject") or "Core Module"
    exam_name = spec.get("exam_name") or spec.get("company_name") or "Competitive & Placement Prep"
    difficulty = spec.get("difficulty", "Intermediate")
    version = spec.get("version", "2.0")
    last_rev = spec.get("last_reviewed", "2026-12-06")

    def _left_accent_box(title_html: str, body_items: List[str], bg_hex: str, border_hex: str, title_hex: str = "#0F172A") -> Table:
        inner = [Paragraph(f"<font color='{title_hex}'><b>{title_html}</b></font>", callout_text)]
        for bi in body_items:
            inner.append(Paragraph(bi, callout_text))
        t = Table([[inner]], colWidths=[avail_w])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(bg_hex)),
            ("LINEBEFORE", (0, 0), (0, -1), 3.2, colors.HexColor(border_hex)),
            ("BOX", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ]))
        return t

    def _chapter_banner(sec_num: str, title: str, anchor_key: str) -> Table:
        p = Paragraph(
            f"<font color='#93C5FD' size='8.5'><b>{_rich_pdf_text(sec_num.upper())}</b></font><br/>"
            f"<font color='#FFFFFF' size='13'><b>{_rich_pdf_text(title)}</b></font>",
            ParagraphStyle("ChapBanner", parent=h1_style, spaceBefore=0, spaceAfter=0, leading=17)
        )
        t = Table([[p]], colWidths=[avail_w])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#0F172A")),
            ("LINEBEFORE", (0, 0), (0, -1), 4.5, colors.HexColor("#2563EB")),
            ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ]))
        return _mark_toc(t, 0, sec_num, title, anchor_key)

    concepts = spec.get("concepts", [])
    code_examples = spec.get("code_examples", [])
    solved_examples = spec.get("solved_examples", [])
    formula_sheet = spec.get("formula_sheet", [])
    practice_questions = spec.get("practice_questions", [])
    key_terms_index = spec.get("key_terms_index", [])

    def _expected_toc_skeleton() -> List[Tuple[int, str, str, int]]:
        sk: List[Tuple[int, str, str, int]] = [(0, "1", "Syllabus Blueprint, Prerequisites & Concept Flow", 0)]
        sec_idx = 2
        for c in concepts:
            sk.append((0, f"Chapter {sec_idx - 1}", c["heading"], 0))
            sec_idx += 1
        if code_examples:
            sk.append((0, f"Module {sec_idx - 1}", "Annotated Code & Architectural Walkthroughs", 0))
            sec_idx += 1
        if solved_examples:
            sk.append((0, f"Section {sec_idx - 1}", f"Graded Worked Numericals & Case Studies ({len(solved_examples)} Problems)", 0))
            sec_idx += 1
        sk.append((0, f"Section {sec_idx - 1}", "Master Formula Compendium & Pitfall Diagnostics", 0))
        sec_idx += 1
        if practice_questions:
            sk.append((0, f"Practice Set", f"Self-Assessment Problem Bank ({len(practice_questions)} Questions)", 0))
            sk.append((0, f"Solution Manual", "Separated Answer Key & Step-by-Step Explanations", 0))
        sk.append((0, "Appendix", "Topical Subject Index & Authoritative Bibliography", 0))
        return sk

    def _build_story(toc_entries: Optional[List[Tuple[int, str, str, int]]]) -> List[Any]:
        story: List[Any] = []

        # ---------------- PAGE 1: PUBLISHER COVER PAGE ----------------
        if OFFICIAL_LOGO_PNG.exists():
            logo_img = RLImage(str(OFFICIAL_LOGO_PNG), width=56 * mm, height=17.1 * mm)
            logo_img.hAlign = "LEFT"
            story.append(logo_img)
            story.append(Spacer(1, 5 * mm))

        pill_tbl = Table(
            [[Paragraph(f"<b>{_rich_pdf_text(cat_disp.upper())}</b>  |  {_rich_pdf_text(subcat)}  |  <b>{_rich_pdf_text(difficulty.upper())} COMPENDIUM</b>", small_cell_hdr)]],
            colWidths=[avail_w],
        )
        pill_tbl.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#1E3A8A")),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ]))
        story.append(pill_tbl)
        story.append(Spacer(1, 7 * mm))

        story.append(Paragraph(_rich_pdf_text(spec["title"]), cover_title))
        story.append(Paragraph(_rich_pdf_text(spec["description"]), cover_sub))

        meta_rows = [
            [Paragraph("<b>Edition Attribute</b>", small_cell_hdr), Paragraph("<b>Course & Curriculum Specification</b>", small_cell_hdr)],
            [Paragraph("Target Examination / Audience", small_cell), Paragraph(_rich_pdf_text(f"{exam_name} — {spec.get('target_audience', 'Students, Graduates & Aspirants')}"), small_cell)],
            [Paragraph("Core Subject & Chapter Focus", small_cell), Paragraph(_rich_pdf_text(f"{spec.get('subject', subcat)} | {spec.get('topic', spec['title'])}"), small_cell)],
            [Paragraph("Book Scope & Depth", small_cell), Paragraph(_rich_pdf_text(f"{len(concepts)} In-Depth Chapters · {len(solved_examples)} Worked Numericals · {len(practice_questions)} Practice Problems"), small_cell)],
            [Paragraph("Formats & Edition Metadata", small_cell), Paragraph(_rich_pdf_text(f"Edition v{version} · Reviewed {last_rev} · Searchable PDF & Editable DOCX"), small_cell)],
            [Paragraph("Academic Publisher", small_cell), Paragraph("Testora Quiz Learning Hub — https://testoraquiz.com", small_cell)],
        ]
        meta_tbl = Table(meta_rows, colWidths=[56 * mm, avail_w - 56 * mm])
        meta_tbl.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0F172A")),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#F8FAFC"), colors.white]),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 5.5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5.5),
            ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ]))
        story.append(meta_tbl)
        story.append(Spacer(1, 6 * mm))

        obj_items = [f"•  {_rich_pdf_text(obj)}" for obj in spec.get("learning_objectives", [])]
        if obj_items:
            story.append(_left_accent_box("Chapter Learning Outcomes", obj_items, "#EFF6FF", "#2563EB", "#1E3A8A"))
            story.append(Spacer(1, 5 * mm))

        story.append(_left_accent_box(
            "Academic Rigor & Verification Standard",
            [_rich_pdf_text(spec.get(
                "editorial_note",
                "Original university- & exam-grade instructional compendium authored for Testora Quiz learners. "
                "Every mathematical formula, derivation, algorithm complexity, code walkthrough, and worked solution is independently verified. "
                "Practice problems appear cleanly separated from answer keys to enable honest self-testing."
            ))],
            "#FFF7ED", "#EA580C", "#7C2D12"
        ))
        story.append(PageBreak())

        # ---------------- PAGE 2: TABLE OF CONTENTS (INDEX) WITH REAL PAGE NUMBERS ----------------
        story.append(Paragraph("Table of Contents & Subject Index", h1_style))
        story.append(Paragraph(
            "Complete chapter index with exact page references. Click any bookmark in your PDF viewer's outline pane to jump directly.",
            ParagraphStyle("TocIntro", parent=body_left, fontSize=8.8, textColor=colors.HexColor("#64748B"), spaceAfter=6)
        ))
        entries = toc_entries if toc_entries else _expected_toc_skeleton()
        toc_rows = [[
            Paragraph("<b>Section</b>", small_cell_hdr),
            Paragraph("<b>Chapter / Module Title</b>", small_cell_hdr),
            Paragraph("<b>Page</b>", ParagraphStyle("TocHdrR", parent=small_cell_hdr, alignment=TA_RIGHT)),
        ]]
        for lvl, sec_num, lbl, pg in entries:
            p_style = toc_lvl0 if lvl == 0 else toc_lvl1
            pg_txt = f"p. {pg}" if pg > 0 else "p. 00"
            toc_rows.append([
                Paragraph(f"<b>{_rich_pdf_text(sec_num)}</b>", small_cell),
                Paragraph(_rich_pdf_text(lbl), p_style),
                Paragraph(pg_txt, toc_pg_style),
            ])
        toc_tbl = Table(toc_rows, colWidths=[37 * mm, avail_w - 55 * mm, 18 * mm], repeatRows=1)
        toc_tbl.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E3A8A")),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
            ("LINEBELOW", (0, 1), (-1, -1), 0.35, colors.HexColor("#E2E8F0")),
            ("GRID", (0, 0), (-1, 0), 0.5, colors.HexColor("#1E3A8A")),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ]))
        story.append(toc_tbl)
        story.append(Spacer(1, 5 * mm))
        if spec.get("topic_summary_box"):
            story.append(_left_accent_box("Executive Scope Summary", [_rich_pdf_text(spec["topic_summary_box"])], "#F8FAFC", "#0F172A", "#0F172A"))
        story.append(PageBreak())

        # ---------------- CHAPTER 0 / SYLLABUS BLUEPRINT & DIAGRAM ----------------
        sec1_title = "Syllabus Blueprint, Prerequisites & Conceptual Pipeline"
        story.append(_chapter_banner("Section 1", sec1_title, "sec_blueprint"))
        story.append(Spacer(1, 4 * mm))
        if spec.get("prerequisites"):
            story.append(Paragraph(f"<b>Required Foundations & Prerequisites:</b> {_rich_pdf_text(spec['prerequisites'])}", body_style))
        if spec.get("syllabus_weightage"):
            story.append(Paragraph(f"<b>Exam Weightage & Assessment Blueprint:</b> {_rich_pdf_text(spec['syllabus_weightage'])}", body_style))
        if spec.get("blueprint_table"):
            bt = spec["blueprint_table"]
            if bt.get("headers") and bt.get("rows"):
                ncols = len(bt["headers"])
                bt_matrix = [[Paragraph(_rich_pdf_text(h), small_cell_hdr) for h in bt["headers"]]]
                for r in bt["rows"]:
                    bt_matrix.append([Paragraph(_rich_pdf_text(c), small_cell) for c in r[:ncols]])
                b_tbl = Table(bt_matrix, colWidths=[avail_w / ncols] * ncols, repeatRows=1)
                b_tbl.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0F172A")),
                    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#F8FAFC"), colors.white]),
                    ("GRID", (0, 0), (-1, -1), 0.45, colors.HexColor("#CBD5E1")),
                    ("TOPPADDING", (0, 0), (-1, -1), 4.5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
                    ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ]))
                story.append(Spacer(1, 3 * mm))
                story.append(b_tbl)

        if spec.get("diagram_nodes"):
            story.append(Spacer(1, 4 * mm))
            story.append(_build_flow_diagram(spec["diagram_nodes"], spec.get("diagram_title", spec.get("topic", "Conceptual Pipeline"))))
            story.append(Spacer(1, 4 * mm))

        # ---------------- CORE CHAPTERS (THEORY, THEOREMS, DERIVATIONS & MATRICES) ----------------
        all_formulas_collected: List[str] = []
        for idx, sec in enumerate(concepts, start=1):
            story.append(Spacer(1, 4 * mm))
            story.append(_chapter_banner(f"Chapter {idx}", sec["heading"], f"chap_{idx}"))
            story.append(Spacer(1, 3 * mm))

            for thm in sec.get("theorems", []):
                story.append(_left_accent_box(
                    f"Theorem / Formal Principle: {_rich_pdf_text(thm.get('name', 'Key Principle'))}",
                    [_rich_pdf_text(thm["statement"])] + ([f"<b>Proof / Intuition:</b> {_rich_pdf_text(thm['proof'])}"] if thm.get("proof") else []),
                    "#EEF2FF", "#4F46E5", "#312E81"
                ))
                story.append(Spacer(1, 3 * mm))

            for para in sec.get("paragraphs", []):
                story.append(Paragraph(_rich_pdf_text(para), body_style))

            if sec.get("derivation"):
                story.append(_left_accent_box(
                    "Step-by-Step Mathematical / Theoretical Derivation",
                    [_rich_pdf_text(dline) for dline in (sec["derivation"] if isinstance(sec["derivation"], list) else [sec["derivation"]])],
                    "#F8FAFC", "#0284C7", "#0369A1"
                ))
                story.append(Spacer(1, 3 * mm))

            if sec.get("summary"):
                story.append(Paragraph(_rich_pdf_text(sec["summary"]), body_style))

            for pt in sec.get("points", []):
                story.append(Paragraph(f"\u2022  {_rich_pdf_text(pt)}", bullet_style))

            for fml in sec.get("formulas", []):
                all_formulas_collected.append(fml)
                f_box = Table(
                    [[Paragraph(f"<font color='#1E3A8A'><b>KEY FORMULA:</b></font>  {_rich_pdf_text(fml)}", formula_style)]],
                    colWidths=[avail_w],
                )
                f_box.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#EFF6FF")),
                    ("LINEBEFORE", (0, 0), (0, -1), 3, colors.HexColor("#2563EB")),
                    ("TOPPADDING", (0, 0), (-1, -1), 5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                    ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ]))
                story.append(Spacer(1, 1.5 * mm))
                story.append(f_box)
                story.append(Spacer(1, 2 * mm))

            if sec.get("table"):
                t_data = sec["table"]
                headers = t_data.get("headers", [])
                rows = t_data.get("rows", [])
                if headers and rows:
                    ncols = len(headers)
                    col_w = [avail_w / ncols] * ncols
                    tbl_matrix = [[Paragraph(_rich_pdf_text(h), small_cell_hdr) for h in headers]]
                    for row in rows:
                        tbl_matrix.append([Paragraph(_rich_pdf_text(cell), small_cell) for cell in row[:ncols]])
                    tbl = Table(tbl_matrix, colWidths=col_w, repeatRows=1)
                    tbl.setStyle(TableStyle([
                        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1D4ED8")),
                        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#F8FAFC"), colors.white]),
                        ("GRID", (0, 0), (-1, -1), 0.45, colors.HexColor("#CBD5E1")),
                        ("VALIGN", (0, 0), (-1, -1), "TOP"),
                        ("TOPPADDING", (0, 0), (-1, -1), 4.5),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
                        ("LEFTPADDING", (0, 0), (-1, -1), 5.5),
                        ("RIGHTPADDING", (0, 0), (-1, -1), 5.5),
                    ]))
                    story.append(Spacer(1, 2.5 * mm))
                    story.append(tbl)
                    story.append(Spacer(1, 4 * mm))

        # ---------------- ANNOTATED CODE & IMPLEMENTATION WALKTHROUGHS ----------------
        if code_examples:
            story.append(PageBreak())
            story.append(_chapter_banner(f"Module {len(concepts) + 1}", "Annotated Code & Architectural Walkthroughs", "sec_code"))
            story.append(Spacer(1, 3 * mm))
            for c_idx, cex in enumerate(code_examples, start=1):
                story.append(Paragraph(f"Implementation {c_idx}: {_rich_pdf_text(cex['title'])}", h2_style))
                if cex.get("explanation"):
                    story.append(Paragraph(_rich_pdf_text(cex["explanation"]), body_style))
                code_lines = "<br/>".join(_rich_pdf_text(line, for_code=True).replace(" ", "&nbsp;") for line in cex["code"].splitlines())
                code_tbl = Table([[Paragraph(code_lines, code_style)]], colWidths=[avail_w])
                code_tbl.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F8FAFC")),
                    ("LINEBEFORE", (0, 0), (0, -1), 3, colors.HexColor("#0F172A")),
                    ("BOX", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
                    ("TOPPADDING", (0, 0), (-1, -1), 5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                    ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ]))
                story.append(code_tbl)
                if cex.get("complexity"):
                    story.append(Paragraph(f"<b>Complexity & Production Notes:</b> {_rich_pdf_text(cex['complexity'])}", body_left))
                story.append(Spacer(1, 3 * mm))

        # ---------------- GRADED WORKED NUMERICALS & CASE STUDIES ----------------
        if solved_examples:
            story.append(PageBreak())
            sec_num_w = len(concepts) + (2 if code_examples else 1)
            story.append(_chapter_banner(f"Section {sec_num_w}", f"Graded Worked Numericals & Case Studies ({len(solved_examples)} Problems)", "sec_worked"))
            story.append(Spacer(1, 4 * mm))
            for ex_idx, ex in enumerate(solved_examples, start=1):
                lvl_tag = ex.get("level", "Exam Standard")
                hdr_line = Paragraph(
                    f"<b>Problem {ex_idx}</b>  <font color='#475569'>[{_rich_pdf_text(lvl_tag)}]</font> — {_rich_pdf_text(ex['problem'])}",
                    ParagraphStyle("ExProb", parent=h2_style, spaceBefore=0, spaceAfter=3, fontSize=10.2)
                )
                sol_para = Paragraph(f"<b>Method & Step-by-Step Solution:</b><br/>{_rich_pdf_text(ex['solution'])}", body_left)
                ans_para = Paragraph(
                    f"<font color='#065F46'><b>Verified Answer:</b></font>  {_rich_pdf_text(ex.get('answer', 'See derivation above'))}",
                    ParagraphStyle("ExAns", parent=formula_style, fontSize=9.2)
                )
                ex_tbl = Table([[hdr_line], [sol_para], [ans_para]], colWidths=[avail_w])
                ex_tbl.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (0, 0), colors.HexColor("#EFF6FF")),
                    ("BACKGROUND", (0, 1), (0, 1), colors.white),
                    ("BACKGROUND", (0, 2), (0, 2), colors.HexColor("#ECFDF5")),
                    ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                    ("LINEBEFORE", (0, 0), (0, -1), 3, colors.HexColor("#2563EB")),
                    ("LINEABOVE", (0, 2), (-1, 2), 0.4, colors.HexColor("#A7F3D0")),
                    ("TOPPADDING", (0, 0), (-1, -1), 5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                    ("LEFTPADDING", (0, 0), (-1, -1), 8),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ]))
                story.append(KeepTogether([ex_tbl, Spacer(1, 3.5 * mm)]))

        # ---------------- MASTER FORMULA COMPENDIUM & PITFALL DIAGNOSTICS ----------------
        story.append(PageBreak())
        sec_num_f = len(concepts) + (2 if code_examples else 1) + (1 if solved_examples else 0)
        story.append(_chapter_banner(f"Section {sec_num_f}", "Master Formula Compendium & Pitfall Diagnostics", "sec_formulas"))
        story.append(Spacer(1, 4 * mm))

        merged_formulas = list(formula_sheet)
        if not merged_formulas and all_formulas_collected:
            merged_formulas = [[f"Rule {i+1}", fml, "Core syllabus relationship"] for i, fml in enumerate(all_formulas_collected[:12])]

        if merged_formulas:
            story.append(Paragraph("Consolidated Formula & Key-Rule Reference Table", h2_style))
            f_matrix = [[
                Paragraph("<b>Topic / Law</b>", small_cell_hdr),
                Paragraph("<b>Expression / Exact Condition</b>", small_cell_hdr),
                Paragraph("<b>Application Scope</b>", small_cell_hdr),
            ]]
            for row in merged_formulas:
                if isinstance(row, dict):
                    vals = [row.get("name", "Formula"), row.get("expression", ""), row.get("notes", "")]
                elif isinstance(row, (list, tuple)) and len(row) >= 2:
                    vals = [row[0], row[1], row[2] if len(row) > 2 else "Standard exam rule"]
                else:
                    vals = ["Key Rule", str(row), "Core"]
                f_matrix.append([Paragraph(_rich_pdf_text(v), small_cell) for v in vals])
            f_tbl = Table(f_matrix, colWidths=[40 * mm, 76 * mm, avail_w - 116 * mm], repeatRows=1)
            f_tbl.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0F172A")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#F8FAFC"), colors.white]),
                ("GRID", (0, 0), (-1, -1), 0.45, colors.HexColor("#CBD5E1")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TOPPADDING", (0, 0), (-1, -1), 4.5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
                ("LEFTPADDING", (0, 0), (-1, -1), 5.5),
            ]))
            story.append(f_tbl)
            story.append(Spacer(1, 4 * mm))

        if spec.get("common_mistakes"):
            story.append(_left_accent_box(
                "Common Examiner Traps & Conceptual Pitfalls to Avoid",
                [f"•  {_rich_pdf_text(m)}" for m in spec["common_mistakes"]],
                "#FEF2F2", "#DC2626", "#991B1B"
            ))
            story.append(Spacer(1, 4 * mm))

        if spec.get("shortcuts_tips"):
            story.append(_left_accent_box(
                "High-Yield Speed Shortcuts & Diagnostic Checks",
                [f"•  {_rich_pdf_text(s)}" for s in spec["shortcuts_tips"]],
                "#ECFDF5", "#059669", "#065F46"
            ))
            story.append(Spacer(1, 4 * mm))

        # ---------------- PRACTICE QUESTIONS & SEPARATED ANSWER KEY / SOLUTIONS ----------------
        if practice_questions:
            story.append(PageBreak())
            story.append(_chapter_banner("Practice Set", f"Self-Assessment Problem Bank ({len(practice_questions)} Questions)", "sec_practice"))
            story.append(Paragraph(
                "Attempt all questions under timed exam conditions before turning to the separated Answer Key & Solution Manual on the following page.",
                ParagraphStyle("PracIntro", parent=body_left, fontSize=8.8, textColor=colors.HexColor("#64748B"), spaceAfter=6)
            ))

            key_grid_entries: List[Tuple[int, str, str, str]] = []
            for q_idx, pq in enumerate(practice_questions, start=1):
                opts = pq.get("options", [])
                opts_text = "    ".join(f"({chr(65 + j)}) {_rich_pdf_text(opt)}" for j, opt in enumerate(opts))
                q_block = [
                    Paragraph(f"<b>Q{q_idx}.</b>  {_rich_pdf_text(pq['question'])}", body_left),
                    Paragraph(opts_text, bullet_style),
                    Spacer(1, 2.2 * mm),
                ]
                story.append(KeepTogether(q_block))

                ans_text = str(pq.get("answer", "")).strip()
                key_letter = "-"
                for j, opt in enumerate(opts):
                    if str(opt).strip().lower() == ans_text.lower() or ans_text.upper() == chr(65 + j):
                        key_letter = chr(65 + j)
                        break
                key_grid_entries.append((q_idx, key_letter, ans_text, str(pq.get("explanation", ""))))

            story.append(PageBreak())
            story.append(_chapter_banner("Solution Manual", "Separated Answer Key & Step-by-Step Explanations", "sec_solutions"))
            story.append(Spacer(1, 3 * mm))

            # Compact Quick Answer Key Table (4-column Q# -> Letter Answer grid)
            quick_rows: List[List[Any]] = [[
                Paragraph("<b>Q#</b>", small_cell_hdr), Paragraph("<b>Ans</b>", small_cell_hdr),
                Paragraph("<b>Q#</b>", small_cell_hdr), Paragraph("<b>Ans</b>", small_cell_hdr),
                Paragraph("<b>Q#</b>", small_cell_hdr), Paragraph("<b>Ans</b>", small_cell_hdr),
                Paragraph("<b>Q#</b>", small_cell_hdr), Paragraph("<b>Ans</b>", small_cell_hdr),
            ]]
            chunk = 4
            n_q = len(key_grid_entries)
            rows_cnt = (n_q + chunk - 1) // chunk
            for r_i in range(rows_cnt):
                row_cells: List[Any] = []
                for c_i in range(chunk):
                    idx_q = r_i + c_i * rows_cnt
                    if idx_q < n_q:
                        qn_num, kl, ans_val, _ = key_grid_entries[idx_q]
                        disp_k = f"{kl} ({ans_val[:14]})" if kl != "-" else ans_val[:18]
                        row_cells.extend([Paragraph(f"<b>{qn_num}</b>", small_cell), Paragraph(_rich_pdf_text(disp_k), small_cell)])
                    else:
                        row_cells.extend([Paragraph("", small_cell), Paragraph("", small_cell)])
                quick_rows.append(row_cells)
            q_tbl = Table(quick_rows, colWidths=[10 * mm, (avail_w - 40 * mm) / 4] * 4)
            q_tbl.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0F172A")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#F8FAFC"), colors.white]),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
                ("TOPPADDING", (0, 0), (-1, -1), 3.5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
                ("LEFTPADDING", (0, 0), (-1, -1), 4),
            ]))
            story.append(q_tbl)
            story.append(Spacer(1, 5 * mm))
            story.append(Paragraph("Complete Verified Solutions", h2_style))

            for qn_num, kl, ans_val, expl in key_grid_entries:
                sol_box = [
                    Paragraph(
                        f"<b>Q{qn_num} Verified Answer:</b> <font color='#065F46'><b>{_rich_pdf_text(ans_val)}</b></font> "
                        f"{f'(Option {kl})' if kl != '-' else ''}<br/>"
                        f"{_rich_pdf_text(expl)}",
                        ParagraphStyle("SolLine", parent=body_left, fontSize=9.2, leading=13.8, spaceAfter=3)
                    )
                ]
                story.append(KeepTogether(sol_box))

        # ---------------- APPENDIX: TOPICAL INDEX, REVISION CHECKLIST & REFERENCES ----------------
        story.append(Spacer(1, 5 * mm))
        story.append(_chapter_banner("Appendix", "Topical Subject Index & Authoritative Bibliography", "sec_appendix"))
        story.append(Spacer(1, 3 * mm))

        if spec.get("revision_summary"):
            story.append(Paragraph("Final Pre-Exam Revision Checklist", h2_style))
            for rev in spec["revision_summary"]:
                story.append(Paragraph(f"\u2713  {_rich_pdf_text(rev)}", bullet_style))

        # Topical index cross-referencing actual sections & pages
        idx_rows = [[Paragraph("<b>Indexed Concept / Module</b>", small_cell_hdr), Paragraph("<b>Section</b>", small_cell_hdr), Paragraph("<b>Page Reference</b>", small_cell_hdr)]]
        for _, sec_num, lbl, pg in (toc_entries or _expected_toc_skeleton()):
            idx_rows.append([Paragraph(_rich_pdf_text(lbl), small_cell), Paragraph(_rich_pdf_text(sec_num), small_cell), Paragraph(f"Page {pg}" if pg > 0 else "-", small_cell)])
        for term in key_terms_index[:10]:
            if isinstance(term, (list, tuple)) and len(term) >= 2:
                idx_rows.append([Paragraph(_rich_pdf_text(term[0]), small_cell), Paragraph(_rich_pdf_text(term[1]), small_cell), Paragraph(_rich_pdf_text(term[2] if len(term) > 2 else "Core Chapters"), small_cell)])
        idx_tbl = Table(idx_rows, colWidths=[avail_w - 58 * mm, 34 * mm, 24 * mm], repeatRows=1)
        idx_tbl.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E3A8A")),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ]))
        story.append(Spacer(1, 3 * mm))
        story.append(Paragraph("Topical Index", h2_style))
        story.append(idx_tbl)

        story.append(Spacer(1, 4 * mm))
        story.append(Paragraph("Authoritative References & Edition Metadata", h2_style))
        for ref in spec.get("references", []):
            story.append(Paragraph(f"\u2022  {_rich_pdf_text(ref)}", bullet_style))
        story.append(Paragraph(
            _rich_pdf_text(f"Published by Testora Quiz Learning Hub (https://testoraquiz.com) | Edition v{version} | Reviewed: {last_rev}"),
            small_cell,
        ))
        return story

    short_hdr = _plain_text(spec["title"])[:64]
    cat_hdr = _plain_text(cat_disp)[:34]

    def _draw_chrome(canvas, _doc):
        canvas.saveState()
        page_num = canvas.getPageNumber()
        canvas.setStrokeColor(colors.HexColor("#2563EB"))
        canvas.setLineWidth(1.6 if page_num == 1 else 0.7)
        canvas.line(18 * mm, A4[1] - 14 * mm, A4[0] - 18 * mm, A4[1] - 14 * mm)
        if page_num > 1:
            canvas.setFont(font_sans, 7.6)
            canvas.setFillColor(colors.HexColor("#64748B"))
            canvas.drawString(18 * mm, A4[1] - 11.8 * mm, f"Testora Quiz | {cat_hdr}")
            canvas.drawRightString(A4[0] - 18 * mm, A4[1] - 11.8 * mm, short_hdr)
        canvas.setStrokeColor(colors.HexColor("#CBD5E1"))
        canvas.setLineWidth(0.5)
        canvas.line(18 * mm, 13 * mm, A4[0] - 18 * mm, 13 * mm)
        canvas.setFont(font_sans, 7.8)
        canvas.setFillColor(colors.HexColor("#64748B"))
        canvas.drawString(18 * mm, 8.5 * mm, f"Testora Quiz (https://testoraquiz.com)  |  Edition v{version}  |  Reviewed {last_rev}")
        canvas.drawRightString(A4[0] - 18 * mm, 8.5 * mm, f"Page {page_num}")
        canvas.restoreState()

    def _make_doc(buffer: BytesIO) -> _BookDocTemplate:
        d = _BookDocTemplate(
            buffer,
            pagesize=A4,
            leftMargin=18 * mm,
            rightMargin=18 * mm,
            topMargin=20 * mm,
            bottomMargin=18 * mm,
            title=_plain_text(spec.get("title", "Testora Quiz Study Notes"))[:120],
            author="Testora Quiz Academic & Placement Team",
        )
        frame = Frame(18 * mm, 17 * mm, A4[0] - 36 * mm, A4[1] - 37 * mm, id="book_frame", topPadding=0, bottomPadding=0, leftPadding=0, rightPadding=0)
        d.addPageTemplates([PageTemplate(id="book_page", frames=[frame], onPage=_draw_chrome)])
        return d

    # Pass 1: Measure real page numbers for every chapter/section/index entry
    buf1 = BytesIO()
    doc1 = _make_doc(buf1)
    doc1.build(_build_story(None))
    measured_toc = list(doc1.toc_entries)

    # Pass 2: Build final PDF with exact verified page numbers in Table of Contents & Index
    buf2 = BytesIO()
    doc2 = _make_doc(buf2)
    doc2.build(_build_story(measured_toc))
    pdf_bytes = buf2.getvalue()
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
    """Renders an editable publisher-grade Word (.docx) compendium mirroring the full PDF structure."""
    doc = DocxDocument()
    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.85)
        section.right_margin = Inches(0.85)
        section.different_first_page_header_footer = True

        hdr_p = section.header.paragraphs[0]
        hdr_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r_hdr = hdr_p.add_run(f"Testora Quiz | {_docx_clean(spec.get('category_display', 'Study Notes'))} | {_docx_clean(spec['title'])[:58]}")
        r_hdr.font.size = Pt(8.5)
        r_hdr.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

        ftr_p = section.footer.paragraphs[0]
        ftr_p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r_ftr = ftr_p.add_run(f"https://testoraquiz.com   |   Edition v{spec.get('version', '2.0')}   |   Page ")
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

    concepts = spec.get("concepts", [])
    code_examples = spec.get("code_examples", [])
    solved_examples = spec.get("solved_examples", [])
    practice_questions = spec.get("practice_questions", [])
    formula_sheet = spec.get("formula_sheet", [])

    # ---------------- COVER PAGE ----------------
    if OFFICIAL_LOGO_PNG.exists():
        p_logo = doc.add_paragraph()
        p_logo.add_run().add_picture(str(OFFICIAL_LOGO_PNG), width=Inches(2.2))

    cat_disp = spec.get("category_display", "Study Material")
    subcat = spec.get("subcategory") or spec.get("subject") or "Core Module"
    exam_name = spec.get("exam_name") or spec.get("company_name") or "Competitive & Placement Prep"
    difficulty = spec.get("difficulty", "Intermediate")
    version = spec.get("version", "2.0")
    last_rev = spec.get("last_reviewed", "2026-12-06")

    p_badge = doc.add_paragraph()
    rb = p_badge.add_run(f"  {cat_disp.upper()}  |  {subcat}  |  {difficulty.upper()} COMPENDIUM  ")
    rb.bold = True
    rb.font.size = Pt(9.5)
    rb.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    _shade_paragraph(p_badge, "1E3A8A")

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
        ("Edition Attribute", "Course & Curriculum Specification"),
        ("Target Examination / Audience", f"{exam_name} — {spec.get('target_audience', 'Students & Aspirants')}"),
        ("Subject & Chapter Topic", f"{spec.get('subject', subcat)} | {spec.get('topic', spec['title'])}"),
        ("Book Scope & Depth", f"{len(concepts)} Chapters · {len(solved_examples)} Worked Numericals · {len(practice_questions)} Practice Problems"),
        ("Version & Review Date", f"Edition v{version} | Reviewed: {last_rev}"),
        ("Official Learning Portal", "https://testoraquiz.com"),
    ]
    for r_i, (k, v) in enumerate(meta_entries):
        row_cells = meta_tbl.rows[r_i].cells
        row_cells[0].text = _docx_clean(k)
        row_cells[1].text = _docx_clean(v)
        if r_i == 0:
            for c in row_cells:
                _shade_cell(c, "0F172A")
                for run in c.paragraphs[0].runs:
                    run.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        elif r_i % 2 == 1:
            for c in row_cells:
                _shade_cell(c, "F8FAFC")

    doc.add_heading("Chapter Learning Outcomes", level=2)
    for obj in spec.get("learning_objectives", []):
        p_o = doc.add_paragraph(_docx_clean(obj), style="List Bullet")
        p_o.paragraph_format.space_after = Pt(2)

    p_ed = doc.add_paragraph()
    re_run = p_ed.add_run(
        _docx_clean(spec.get(
            "editorial_note",
            "Original academic compendium created for Testora Quiz Learners. Every derivation, formula, and worked solution is verified."
        ))
    )
    re_run.font.size = Pt(9.5)
    re_run.font.color.rgb = RGBColor(0x7C, 0x2D, 0x12)
    _shade_paragraph(p_ed, "FFF7ED")

    doc.add_page_break()

    # ---------------- TABLE OF CONTENTS & INDEX ----------------
    h_toc = doc.add_heading("Table of Contents & Subject Index", level=1)
    for r in h_toc.runs:
        r.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    toc_entries_doc: List[Tuple[str, str]] = [("Section 1", "Syllabus Blueprint, Prerequisites & Conceptual Pipeline")]
    for idx, c in enumerate(concepts, start=1):
        toc_entries_doc.append((f"Chapter {idx}", _docx_clean(c["heading"])))
    if code_examples:
        toc_entries_doc.append(("Code Lab", "Annotated Code & Architectural Walkthroughs"))
    if solved_examples:
        toc_entries_doc.append(("Numericals", f"Graded Worked Numericals & Case Studies ({len(solved_examples)} Problems)"))
    toc_entries_doc.append(("Compendium", "Master Formula Sheet, Traps & Shortcuts"))
    if practice_questions:
        toc_entries_doc.append(("Practice Set", f"Self-Assessment Problem Bank ({len(practice_questions)} Questions)"))
        toc_entries_doc.append(("Solutions", "Separated Answer Key & Step-by-Step Explanations"))
    toc_entries_doc.append(("Appendix", "Revision Checklist & Bibliography"))

    toc_dt = doc.add_table(rows=1 + len(toc_entries_doc), cols=2)
    toc_dt.style = "Table Grid"
    toc_dt.rows[0].cells[0].text = "Section"
    toc_dt.rows[0].cells[1].text = "Module / Chapter Title"
    for c in toc_dt.rows[0].cells:
        _shade_cell(c, "1E3A8A")
        for run in c.paragraphs[0].runs:
            run.bold = True
            run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    for r_i, (s_num, s_tit) in enumerate(toc_entries_doc, start=1):
        toc_dt.rows[r_i].cells[0].text = s_num
        toc_dt.rows[r_i].cells[1].text = s_tit
        if r_i % 2 == 1:
            for c in toc_dt.rows[r_i].cells:
                _shade_cell(c, "F8FAFC")

    if spec.get("prerequisites"):
        doc.add_paragraph(f"Prerequisites: {_docx_clean(spec['prerequisites'])}")
    if spec.get("syllabus_weightage"):
        doc.add_paragraph(f"Examination Relevance: {_docx_clean(spec['syllabus_weightage'])}")
    if spec.get("diagram_nodes"):
        p_diag = doc.add_paragraph()
        p_diag.add_run("Conceptual Workflow: " + "  →  ".join(_docx_clean(n) for n in spec["diagram_nodes"])).bold = True
        _shade_paragraph(p_diag, "EFF6FF")

    doc.add_page_break()

    # ---------------- CORE CHAPTERS ----------------
    for idx, sec in enumerate(concepts, start=1):
        h_ch = doc.add_heading(f"Chapter {idx}: {_docx_clean(sec['heading'])}", level=1)
        for r in h_ch.runs:
            r.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

        for thm in sec.get("theorems", []):
            p_th = doc.add_paragraph()
            rt1 = p_th.add_run(f"Theorem / Formal Principle — {_docx_clean(thm.get('name', 'Key Principle'))}: ")
            rt1.bold = True
            rt1.font.color.rgb = RGBColor(0x31, 0x2E, 0x81)
            p_th.add_run(_docx_clean(thm["statement"]))
            if thm.get("proof"):
                p_th.add_run(f"\nProof / Intuition: {_docx_clean(thm['proof'])}")
            _shade_paragraph(p_th, "EEF2FF")

        for para in sec.get("paragraphs", []):
            doc.add_paragraph(_docx_clean(para))

        if sec.get("derivation"):
            p_dv = doc.add_paragraph()
            rd = p_dv.add_run("Derivation Steps:\n")
            rd.bold = True
            d_lines = sec["derivation"] if isinstance(sec["derivation"], list) else [sec["derivation"]]
            p_dv.add_run("\n".join(_docx_clean(x) for x in d_lines))
            _shade_paragraph(p_dv, "F8FAFC")

        if sec.get("summary"):
            doc.add_paragraph(_docx_clean(sec["summary"]))
        for pt in sec.get("points", []):
            doc.add_paragraph(_docx_clean(pt), style="List Bullet")
        for fml in sec.get("formulas", []):
            pf = doc.add_paragraph()
            rf = pf.add_run(f"KEY FORMULA: {_docx_clean(fml)}")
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
    if code_examples:
        doc.add_page_break()
        h_code = doc.add_heading("Annotated Code & Architectural Walkthroughs", level=1)
        for r in h_code.runs:
            r.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
        for idx, cex in enumerate(code_examples, start=1):
            doc.add_heading(f"Implementation {idx}: {_docx_clean(cex['title'])}", level=2)
            if cex.get("explanation"):
                doc.add_paragraph(_docx_clean(cex["explanation"]))
            pc = doc.add_paragraph()
            rc = pc.add_run(cex["code"])
            rc.font.name = "Consolas"
            rc.font.size = Pt(9)
            _shade_paragraph(pc, "F1F5F9")
            if cex.get("complexity"):
                doc.add_paragraph(f"Complexity & Production Notes: {_docx_clean(cex['complexity'])}")

    # ---------------- WORKED SOLVED EXAMPLES ----------------
    if solved_examples:
        doc.add_page_break()
        h_ex = doc.add_heading(f"Graded Worked Numericals & Case Studies ({len(solved_examples)} Problems)", level=1)
        for r in h_ex.runs:
            r.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
        for idx, ex in enumerate(solved_examples, start=1):
            lvl_tag = ex.get("level", "Exam Standard")
            doc.add_heading(f"Problem {idx} [{lvl_tag}]: {_docx_clean(ex['problem'])}", level=3)
            doc.add_paragraph(f"Solution Strategy & Steps:\n{_docx_clean(ex['solution'])}")
            if ex.get("answer"):
                pa = doc.add_paragraph()
                ra = pa.add_run(f"Verified Answer: {_docx_clean(ex['answer'])}")
                ra.bold = True
                ra.font.color.rgb = RGBColor(0x06, 0x5F, 0x46)
                _shade_paragraph(pa, "ECFDF5")

    # ---------------- FORMULA COMPENDIUM & PITFALLS ----------------
    if formula_sheet or spec.get("common_mistakes") or spec.get("shortcuts_tips"):
        doc.add_page_break()
        h_ms = doc.add_heading("Master Formula Compendium, Traps & Shortcuts", level=1)
        for r in h_ms.runs:
            r.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
        if formula_sheet:
            ftbl = doc.add_table(rows=1 + len(formula_sheet), cols=3)
            ftbl.style = "Table Grid"
            for ci, hn in enumerate(["Topic / Law", "Formula / Condition", "Application Scope"]):
                c = ftbl.rows[0].cells[ci]
                c.text = hn
                _shade_cell(c, "0F172A")
                for run in c.paragraphs[0].runs:
                    run.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            for ri, row in enumerate(formula_sheet, start=1):
                vals = (
                    [row.get("name", "Rule"), row.get("expression", ""), row.get("notes", "")]
                    if isinstance(row, dict)
                    else [row[0], row[1], row[2] if len(row) > 2 else ""]
                )
                for ci in range(3):
                    ftbl.rows[ri].cells[ci].text = _docx_clean(vals[ci])
                    if ri % 2 == 1:
                        _shade_cell(ftbl.rows[ri].cells[ci], "F8FAFC")
        if spec.get("common_mistakes"):
            doc.add_heading("Common Examiner Traps to Avoid", level=2)
            for m in spec["common_mistakes"]:
                doc.add_paragraph(_docx_clean(m), style="List Bullet")
        if spec.get("shortcuts_tips"):
            doc.add_heading("Exam Shortcuts & Speed Techniques", level=2)
            for s in spec["shortcuts_tips"]:
                doc.add_paragraph(_docx_clean(s), style="List Bullet")

    # ---------------- PRACTICE QUESTIONS & SEPARATED ANSWER KEY ----------------
    if practice_questions:
        doc.add_page_break()
        h_pq = doc.add_heading(f"Self-Assessment Practice Bank ({len(practice_questions)} Questions)", level=1)
        for r in h_pq.runs:
            r.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
        for q_i, pq in enumerate(practice_questions, start=1):
            p_q = doc.add_paragraph()
            rq = p_q.add_run(f"Q{q_i}. {_docx_clean(pq['question'])}")
            rq.bold = True
            opts_line = "   ".join(f"({chr(65 + j)}) {_docx_clean(opt)}" for j, opt in enumerate(pq.get("options", [])))
            doc.add_paragraph(opts_line)

        doc.add_page_break()
        h_ans = doc.add_heading("Separated Answer Key & Step-by-Step Explanations", level=1)
        for r in h_ans.runs:
            r.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
        a_tbl = doc.add_table(rows=1 + len(practice_questions), cols=3)
        a_tbl.style = "Table Grid"
        for c_i, h in enumerate(["Q#", "Verified Answer", "Detailed Step-by-Step Solution"]):
            cell = a_tbl.rows[0].cells[c_i]
            cell.text = h
            _shade_cell(cell, "0F172A")
            for run in cell.paragraphs[0].runs:
                run.bold = True
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        for q_i, pq in enumerate(practice_questions, start=1):
            row = a_tbl.rows[q_i].cells
            row[0].text = str(q_i)
            row[1].text = _docx_clean(pq["answer"])
            row[2].text = _docx_clean(pq["explanation"])

    # ---------------- REVISION & REFERENCES ----------------
    h_rev = doc.add_heading("Pre-Exam Revision Checklist & Authoritative References", level=1)
    for r in h_rev.runs:
        r.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
    for rev in spec.get("revision_summary", []):
        doc.add_paragraph(_docx_clean(rev), style="List Bullet")
    doc.add_heading("References & Edition Metadata", level=2)
    for ref in spec.get("references", []):
        doc.add_paragraph(_docx_clean(ref), style="List Bullet")
    doc.add_paragraph(f"Published by Testora Quiz (https://testoraquiz.com) | Edition v{version} | Last Reviewed: {last_rev}")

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

    if not pdf_bytes.startswith(b"%PDF-") or page_count < 6:
        raise ValueError(f"Generated PDF invalid or too short for {slug}: pages={page_count}")

    loaded_docx = DocxDocument(BytesIO(docx_bytes))
    if len(loaded_docx.paragraphs) < 12:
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
        "version": spec.get("version", "2.0"),
        "last_reviewed": spec.get("last_reviewed", "2026-12-06"),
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
