"""CSV exporter for legal cases."""

import csv
import io


def export_to_csv(cases: list) -> str:
    """
    Serialise a list of case dicts to a CSV string.

    Returns the CSV content as a UTF-8 string (with BOM for Excel compatibility).
    """
    output = io.StringIO()
    fieldnames = [
        "id", "title", "court", "date", "year",
        "summary", "url", "keywords", "source",
    ]
    writer = csv.DictWriter(
        output,
        fieldnames=fieldnames,
        extrasaction="ignore",
        lineterminator="\r\n",
    )
    writer.writeheader()
    for case in cases:
        row = dict(case)
        # Flatten keywords list to a semicolon-separated string
        if isinstance(row.get("keywords"), list):
            row["keywords"] = "; ".join(row["keywords"])
        # Strip full_text to keep the CSV manageable
        row.pop("full_text", None)
        writer.writerow(row)

    return "\ufeff" + output.getvalue()
