"""
SA Legal Case Search – Flask application entry point.
"""

import logging
import os
from datetime import datetime
from collections import Counter

# ---------------------------------------------------------------------------
# Optional dependency imports with graceful fallback
# ---------------------------------------------------------------------------

try:
    from flask import (
        Flask, render_template, request, jsonify,
        send_file, flash, redirect, url_for, abort,
    )
    import io
    FLASK_AVAILABLE = True
except ImportError as exc:
    raise SystemExit(f"Flask is required: {exc}") from exc

try:
    from cachetools import TTLCache
    _cache = TTLCache(maxsize=256, ttl=3600)
    CACHE_AVAILABLE = True
except ImportError:
    _cache = {}
    CACHE_AVAILABLE = False

try:
    from flask_limiter import Limiter
    from flask_limiter.util import get_remote_address
    LIMITER_AVAILABLE = True
except ImportError:
    LIMITER_AVAILABLE = False

# Internal modules
try:
    from scrapers.saflii_scraper import SAFLIIScraper
    SAFLII_AVAILABLE = True
except ImportError:
    SAFLII_AVAILABLE = False

try:
    from scrapers.google_scholar_scraper import GoogleScholarScraper
    SCHOLAR_AVAILABLE = True
except ImportError:
    SCHOLAR_AVAILABLE = False

try:
    from nlp.summarizer import CaseSummarizer
    summarizer = CaseSummarizer()
    NLP_AVAILABLE = True
except Exception:
    summarizer = None
    NLP_AVAILABLE = False

try:
    from exporters.csv_exporter import export_to_csv
    from exporters.pdf_exporter import export_to_pdf
    from exporters.text_exporter import export_to_text
    EXPORTERS_AVAILABLE = True
except ImportError:
    EXPORTERS_AVAILABLE = False

try:
    from demo_data.cases import DEMO_CASES
    DEMO_AVAILABLE = True
except ImportError:
    DEMO_CASES = []
    DEMO_AVAILABLE = False

# ---------------------------------------------------------------------------
# App factory
# ---------------------------------------------------------------------------

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or os.urandom(32)
if not os.environ.get("FLASK_SECRET_KEY"):
    logger.warning(
        "FLASK_SECRET_KEY is not set; using a random key. "
        "Sessions will be invalidated on every restart. "
        "Set FLASK_SECRET_KEY in production."
    )


# ---------------------------------------------------------------------------
# Template filters & context processors
# ---------------------------------------------------------------------------

@app.template_filter("court_badge_class")
def court_badge_class(court: str) -> str:
    """Map a court name to a CSS badge class."""
    court_lower = (court or "").lower()
    if "constitutional" in court_lower:
        return "badge-cc"
    if "supreme court of appeal" in court_lower:
        return "badge-sca"
    if "gauteng" in court_lower:
        return "badge-hc-gauteng"
    if "western cape" in court_lower:
        return "badge-hc-wc"
    if "kwazulu" in court_lower or "kzn" in court_lower:
        return "badge-hc-kzn"
    if "eastern cape" in court_lower:
        return "badge-hc-ec"
    if "labour" in court_lower:
        return "badge-labour"
    if "magistrate" in court_lower:
        return "badge-mag"
    if "regulator" in court_lower:
        return "badge-ir"
    return "badge-default"


@app.context_processor
def inject_globals():
    return {"now": datetime.now()}

if LIMITER_AVAILABLE:
    limiter = Limiter(
        key_func=get_remote_address,
        app=app,
        default_limits=["200 per hour", "50 per minute"],
        storage_uri="memory://",
    )
else:
    limiter = None

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

COURT_OPTIONS = [
    ("", "All Courts"),
    ("Constitutional Court", "Constitutional Court"),
    ("Supreme Court of Appeal", "Supreme Court of Appeal"),
    ("Gauteng High Court", "Gauteng High Court"),
    ("Western Cape High Court", "Western Cape High Court"),
    ("KwaZulu-Natal High Court", "KwaZulu-Natal High Court"),
    ("Eastern Cape High Court", "Eastern Cape High Court"),
    ("Labour Court", "Labour Court"),
    ("Magistrates Court", "Magistrates Court"),
    ("Information Regulator", "Information Regulator"),
]


def _cache_key(*args) -> str:
    return "|".join(str(a) for a in args)


def _get_cached(key):
    return _cache.get(key)


def _set_cached(key, value):
    try:
        _cache[key] = value
    except Exception:
        pass


def _filter_demo(keyword="", start_date="", end_date="", court="") -> list:
    """Filter DEMO_CASES by the provided criteria."""
    results = list(DEMO_CASES)

    if keyword:
        kw = keyword.lower()
        results = [
            c for c in results
            if kw in c.get("title", "").lower()
            or kw in c.get("summary", "").lower()
            or kw in c.get("full_text", "").lower()
            or any(kw in k.lower() for k in c.get("keywords", []))
        ]

    if start_date:
        try:
            sd = datetime.fromisoformat(start_date)
            results = [
                c for c in results
                if c.get("date") and datetime.fromisoformat(c["date"]) >= sd
            ]
        except ValueError:
            pass

    if end_date:
        try:
            ed = datetime.fromisoformat(end_date)
            results = [
                c for c in results
                if c.get("date") and datetime.fromisoformat(c["date"]) <= ed
            ]
        except ValueError:
            pass

    if court:
        results = [
            c for c in results
            if court.lower() in c.get("court", "").lower()
        ]

    return results


def _do_search(keyword, start_date, end_date, court, sources) -> list:
    """
    Orchestrates a live search; falls back to filtered demo data on any error.
    """
    key = _cache_key(keyword, start_date, end_date, court, ",".join(sorted(sources)))
    cached = _get_cached(key)
    if cached is not None:
        return cached

    cases = []

    if "saflii" in sources and SAFLII_AVAILABLE:
        try:
            scraper = SAFLIIScraper()
            scraped = scraper.search(keyword, start_date, end_date, court, max_results=15)
            cases.extend(scraped)
        except Exception as exc:
            logger.warning("SAFLII scrape failed: %s", exc)

    if "scholar" in sources and SCHOLAR_AVAILABLE:
        try:
            scraper = GoogleScholarScraper()
            scraped = scraper.search(keyword, start_date, end_date, court, max_results=10)
            cases.extend(scraped)
        except Exception as exc:
            logger.warning("Google Scholar scrape failed: %s", exc)

    # Fall back to demo data if scraping returned nothing
    if not cases:
        logger.info("No live results; using demo data.")
        cases = _filter_demo(keyword, start_date, end_date, court)
        if not cases and DEMO_AVAILABLE:
            cases = list(DEMO_CASES)

    _set_cached(key, cases)
    return cases


def _stats(cases: list) -> dict:
    courts = Counter(c.get("court", "Unknown") for c in cases)
    years = Counter(c.get("year") for c in cases if c.get("year"))
    sources = Counter(c.get("source", "Unknown") for c in cases)
    dates = [c["date"] for c in cases if c.get("date")]
    return {
        "total": len(cases),
        "courts": dict(courts.most_common()),
        "years": dict(sorted(years.items())),
        "sources": dict(sources),
        "date_min": min(dates) if dates else "",
        "date_max": max(dates) if dates else "",
    }


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.route("/")
def index():
    stats = _stats(DEMO_CASES)
    recent_cases = sorted(
        DEMO_CASES,
        key=lambda c: c.get("date", ""),
        reverse=True,
    )[:6]
    return render_template(
        "index.html",
        stats=stats,
        recent_cases=recent_cases,
        court_options=COURT_OPTIONS,
    )


@app.route("/search")
def search():
    keyword = request.args.get("keyword", "").strip()
    start_date = request.args.get("start_date", "").strip()
    end_date = request.args.get("end_date", "").strip()
    court = request.args.get("court", "").strip()
    sources_raw = request.args.getlist("source")
    sources = sources_raw if sources_raw else ["saflii", "demo"]
    sort_by = request.args.get("sort", "date_desc")
    page = max(1, int(request.args.get("page", 1)))
    per_page = 10

    if not keyword and not court and not start_date and not end_date:
        flash("Please enter at least one search criterion.", "warning")
        return redirect(url_for("index"))

    cases = _do_search(keyword, start_date, end_date, court, sources)

    # Sort
    if sort_by == "date_desc":
        cases = sorted(cases, key=lambda c: c.get("date", ""), reverse=True)
    elif sort_by == "date_asc":
        cases = sorted(cases, key=lambda c: c.get("date", ""))
    elif sort_by == "title":
        cases = sorted(cases, key=lambda c: c.get("title", "").lower())

    total = len(cases)
    total_pages = max(1, (total + per_page - 1) // per_page)
    page = min(page, total_pages)
    paginated = cases[(page - 1) * per_page: page * per_page]

    return render_template(
        "results.html",
        cases=paginated,
        total=total,
        page=page,
        total_pages=total_pages,
        keyword=keyword,
        start_date=start_date,
        end_date=end_date,
        court=court,
        sources=sources,
        sort_by=sort_by,
        court_options=COURT_OPTIONS,
        # Pass all cases (not paginated) for export purposes via session-less param
        all_case_ids=[c["id"] for c in cases],
    )


@app.route("/case/<case_id>")
def case_detail(case_id):
    # Look up in demo data first, then try to reconstruct from a cache key
    case = next((c for c in DEMO_CASES if c["id"] == case_id), None)

    if case is None:
        # Check all cached searches
        for val in _cache.values() if CACHE_AVAILABLE else []:
            if isinstance(val, list):
                hit = next((c for c in val if c.get("id") == case_id), None)
                if hit:
                    case = hit
                    break

    if case is None:
        abort(404)

    ai_summary = ""
    key_principles = []
    if NLP_AVAILABLE and summarizer:
        text = case.get("full_text") or case.get("summary", "")
        if text:
            try:
                ai_summary = summarizer.summarize(text, sentences=6)
                key_principles = summarizer.extract_key_principles(text)
            except Exception as exc:
                logger.warning("Summarization failed: %s", exc)

    return render_template(
        "case_detail.html",
        case=case,
        ai_summary=ai_summary,
        key_principles=key_principles,
    )


# ---------------------------------------------------------------------------
# Export routes
# ---------------------------------------------------------------------------

def _resolve_export_cases(request) -> list:
    """Resolve the list of cases to export from request args."""
    ids = request.args.getlist("id")
    keyword = request.args.get("keyword", "")
    start_date = request.args.get("start_date", "")
    end_date = request.args.get("end_date", "")
    court = request.args.get("court", "")

    if ids:
        all_cases = list(DEMO_CASES)
        for val in (_cache.values() if CACHE_AVAILABLE else []):
            if isinstance(val, list):
                all_cases.extend(val)
        seen = set()
        result = []
        for c in all_cases:
            if c.get("id") in ids and c["id"] not in seen:
                result.append(c)
                seen.add(c["id"])
        return result

    if keyword or court or start_date or end_date:
        return _filter_demo(keyword, start_date, end_date, court)

    return list(DEMO_CASES)


@app.route("/export/csv")
def export_csv():
    if not EXPORTERS_AVAILABLE:
        return "Export functionality unavailable (missing dependencies).", 503
    cases = _resolve_export_cases(request)
    csv_data = export_to_csv(cases)
    buf = io.BytesIO(csv_data.encode("utf-8-sig"))
    buf.seek(0)
    return send_file(
        buf,
        mimetype="text/csv",
        as_attachment=True,
        download_name="sa_legal_cases.csv",
    )


@app.route("/export/pdf")
def export_pdf():
    if not EXPORTERS_AVAILABLE:
        return "Export functionality unavailable (missing dependencies).", 503
    cases = _resolve_export_cases(request)
    keyword = request.args.get("keyword", "Legal Cases")
    title = f"SA Legal Case Search – {keyword}" if keyword else "SA Legal Case Search"
    pdf_bytes = export_to_pdf(cases, title=title)
    buf = io.BytesIO(pdf_bytes)
    buf.seek(0)
    return send_file(
        buf,
        mimetype="application/pdf",
        as_attachment=True,
        download_name="sa_legal_cases.pdf",
    )


@app.route("/export/text")
def export_text():
    if not EXPORTERS_AVAILABLE:
        return "Export functionality unavailable (missing dependencies).", 503
    cases = _resolve_export_cases(request)
    txt = export_to_text(cases)
    buf = io.BytesIO(txt.encode("utf-8"))
    buf.seek(0)
    return send_file(
        buf,
        mimetype="text/plain",
        as_attachment=True,
        download_name="sa_legal_cases.txt",
    )


# ---------------------------------------------------------------------------
# API endpoints
# ---------------------------------------------------------------------------

@app.route("/api/stats")
def api_stats():
    cases = list(DEMO_CASES)
    return jsonify(_stats(cases))


@app.route("/api/trends")
def api_trends():
    cases = list(DEMO_CASES)
    years = Counter(c.get("year") for c in cases if c.get("year"))
    courts = Counter(c.get("court", "Unknown") for c in cases)
    keywords: Counter = Counter()
    for c in cases:
        for kw in c.get("keywords", []):
            keywords[kw] += 1

    return jsonify(
        {
            "year_trends": [
                {"year": y, "count": cnt}
                for y, cnt in sorted(years.items())
            ],
            "court_distribution": [
                {"court": court, "count": cnt}
                for court, cnt in courts.most_common(10)
            ],
            "top_keywords": [
                {"keyword": kw, "count": cnt}
                for kw, cnt in keywords.most_common(15)
            ],
        }
    )


# ---------------------------------------------------------------------------
# Error handlers
# ---------------------------------------------------------------------------

@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404


@app.errorhandler(429)
def rate_limited(e):
    return (
        jsonify({"error": "Rate limit exceeded. Please wait before retrying."}),
        429,
    )


@app.errorhandler(500)
def server_error(e):
    logger.error("Internal server error: %s", e)
    return render_template("500.html"), 500


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    app.run(host="0.0.0.0", port=port, debug=debug)
