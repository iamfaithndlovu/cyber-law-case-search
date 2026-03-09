"""Plain-text exporter for legal cases."""

from datetime import datetime


def export_to_text(cases: list) -> str:
    """
    Serialise a list of case dicts to a formatted plain-text string.

    Returns the full text ready for download as a .txt file.
    """
    lines = [
        "SA LEGAL CASE SEARCH – EXPORTED RESULTS",
        "=" * 60,
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"Total cases: {len(cases)}",
        "=" * 60,
        "",
    ]

    for idx, case in enumerate(cases, 1):
        lines.append(f"CASE {idx}")
        lines.append("-" * 40)
        lines.append(f"Title  : {case.get('title', 'Unknown')}")
        lines.append(f"Court  : {case.get('court', 'Unknown')}")
        lines.append(f"Date   : {case.get('date', 'Unknown')}")
        lines.append(f"Source : {case.get('source', 'Unknown')}")
        lines.append(f"URL    : {case.get('url', '')}")

        keywords = case.get("keywords", [])
        if isinstance(keywords, list):
            keywords = ", ".join(keywords)
        if keywords:
            lines.append(f"Keywords: {keywords}")

        summary = case.get("summary", "")
        if summary:
            lines.append("")
            lines.append("Summary:")
            # Wrap at ~80 chars for readability
            for chunk in _wrap(summary, 80):
                lines.append(f"  {chunk}")

        full_text = case.get("full_text", "")
        if full_text and full_text != summary:
            lines.append("")
            lines.append("Full Text (excerpt):")
            for chunk in _wrap(full_text[:2000], 80):
                lines.append(f"  {chunk}")
            if len(full_text) > 2000:
                lines.append("  [... text truncated ...]")

        lines.append("")

    return "\n".join(lines)


def _wrap(text: str, width: int) -> list:
    """Simple word-wrap helper."""
    words = text.split()
    current, result = [], []
    current_len = 0
    for word in words:
        if current_len + len(word) + (1 if current else 0) > width:
            result.append(" ".join(current))
            current = [word]
            current_len = len(word)
        else:
            current.append(word)
            current_len += len(word) + (1 if len(current) > 1 else 0)
    if current:
        result.append(" ".join(current))
    return result
