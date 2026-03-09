"""PDF exporter for legal cases using fpdf2."""

import logging
from datetime import datetime

logger = logging.getLogger(__name__)

try:
    from fpdf import FPDF
    FPDF_AVAILABLE = True
except ImportError:
    FPDF_AVAILABLE = False


def export_to_pdf(cases: list, title: str = "SA Legal Case Search Results") -> bytes:
    """
    Generate a PDF document from a list of case dicts.

    Returns the PDF as bytes. Falls back to a plain UTF-8 bytes message
    if fpdf2 is not installed.
    """
    if not FPDF_AVAILABLE:
        logger.warning("fpdf2 not installed; returning plain-text bytes.")
        return _plain_text_fallback(cases, title).encode("utf-8")

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    # -- Title page header --
    pdf.set_font("Helvetica", "B", 20)
    pdf.set_text_color(31, 73, 125)
    pdf.multi_cell(0, 12, _safe(title), align="C")
    pdf.ln(4)

    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(100, 100, 100)
    generated = datetime.now().strftime("%d %B %Y at %H:%M")
    pdf.cell(0, 8, f"Generated: {generated}  |  Total cases: {len(cases)}", align="C")
    pdf.ln(6)

    pdf.set_draw_color(31, 73, 125)
    pdf.set_line_width(0.5)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(8)

    # -- Cases --
    for idx, case in enumerate(cases, 1):
        _write_case(pdf, idx, case)

    return bytes(pdf.output())


# ------------------------------------------------------------------
# Internal helpers
# ------------------------------------------------------------------

def _write_case(pdf: "FPDF", idx: int, case: dict) -> None:
    """Write a single case section to the PDF."""
    lm = pdf.l_margin

    # Case title
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(31, 73, 125)
    title_text = f"{idx}. {_safe(case.get('title', 'Untitled'))}"
    pdf.set_x(lm)
    pdf.multi_cell(0, 8, title_text)
    pdf.ln(0)
    pdf.ln(1)

    # Metadata row
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(80, 80, 80)
    meta = (
        f"Court: {_safe(case.get('court', 'Unknown'))}   |   "
        f"Date: {_safe(case.get('date', 'Unknown'))}   |   "
        f"Source: {_safe(case.get('source', 'Unknown'))}"
    )
    pdf.set_x(lm)
    pdf.multi_cell(0, 6, meta)
    pdf.ln(0)

    url = case.get("url", "")
    if url:
        pdf.set_font("Helvetica", "", 8)
        pdf.set_text_color(0, 102, 204)
        safe_url = _safe(url[:70])
        if safe_url:
            pdf.set_x(lm)
            pdf.multi_cell(0, 5, safe_url)
            pdf.ln(0)

    # Keywords
    keywords = case.get("keywords", [])
    if isinstance(keywords, list):
        keywords = ", ".join(keywords)
    if keywords:
        pdf.set_font("Helvetica", "", 9)
        pdf.set_text_color(60, 60, 60)
        pdf.set_x(lm)
        pdf.multi_cell(0, 5, f"Keywords: {_safe(keywords)}")
        pdf.ln(0)

    pdf.ln(2)

    # Summary
    summary = case.get("summary", "")
    if summary:
        pdf.set_font("Helvetica", "B", 10)
        pdf.set_text_color(31, 73, 125)
        pdf.set_x(lm)
        pdf.cell(0, 7, "Summary", ln=True)
        pdf.set_font("Helvetica", "", 9)
        pdf.set_text_color(40, 40, 40)
        pdf.set_x(lm)
        pdf.multi_cell(0, 5, _safe(summary[:1500]))
        pdf.ln(0)
        pdf.ln(2)

    # Divider
    pdf.set_draw_color(200, 200, 200)
    pdf.set_line_width(0.2)
    pdf.line(lm, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(6)


def _safe(text: str) -> str:
    """Replace non-latin-1 characters so FPDF core fonts can render them."""
    if not text:
        return ""
    replacements = {
        "\u2019": "'",  "\u2018": "'",  "\u201c": '"',  "\u201d": '"',
        "\u2013": "-",  "\u2014": "--", "\u2026": "...", "\u00a0": " ",
        "\u2022": "*",  "\u00b7": ".",  "\u2032": "'",  "\u00ae": "(R)",
        "\u00a9": "(C)", "\u2122": "(TM)",
    }
    for src, dst in replacements.items():
        text = text.replace(src, dst)
    # Final safety net: encode to latin-1, replacing any remaining characters
    return text.encode("latin-1", errors="replace").decode("latin-1")


def _plain_text_fallback(cases: list, title: str) -> str:
    lines = [title, "=" * 60, ""]
    for idx, case in enumerate(cases, 1):
        lines.append(f"{idx}. {case.get('title', 'Untitled')}")
        lines.append(f"   Court: {case.get('court', '')}  Date: {case.get('date', '')}")
        lines.append(f"   {case.get('summary', '')[:300]}")
        lines.append("")
    return "\n".join(lines)
