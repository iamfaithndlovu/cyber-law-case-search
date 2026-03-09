"""
SAFLII (Southern African Legal Information Institute) scraper.
Fetches case data from saflii.org using requests and BeautifulSoup.
"""

import time
import logging
from datetime import datetime

try:
    import requests
    from bs4 import BeautifulSoup
    SCRAPING_AVAILABLE = True
except ImportError:
    SCRAPING_AVAILABLE = False

logger = logging.getLogger(__name__)

SAFLII_BASE = "https://www.saflii.org"
SEARCH_URL = f"{SAFLII_BASE}/cgi-bin/search_saflii.cgi"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (compatible; SALegalCaseSearch/1.0; "
        "+https://github.com/sa-legal-search)"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-ZA,en;q=0.9",
}


class SAFLIIScraper:
    """Scrapes case law from saflii.org."""

    def __init__(self, timeout: int = 15, rate_limit_delay: float = 1.5):
        self.timeout = timeout
        self.rate_limit_delay = rate_limit_delay
        self.session = None
        if SCRAPING_AVAILABLE:
            self.session = requests.Session()
            self.session.headers.update(HEADERS)

    def search(
        self,
        keyword: str,
        start_date: str = "",
        end_date: str = "",
        court: str = "",
        max_results: int = 20,
    ) -> list:
        """
        Search SAFLII for cases matching the given criteria.

        Args:
            keyword: Search terms.
            start_date: ISO date string YYYY-MM-DD (optional).
            end_date: ISO date string YYYY-MM-DD (optional).
            court: Court filter string (optional).
            max_results: Maximum number of results to return.

        Returns:
            List of case dicts with keys: id, title, court, date, summary, url, full_text.
        """
        if not SCRAPING_AVAILABLE or self.session is None:
            logger.warning("Scraping libraries not available; returning empty list.")
            return []

        params = self._build_params(keyword, start_date, end_date, court)

        try:
            response = self.session.get(
                SEARCH_URL, params=params, timeout=self.timeout
            )
            response.raise_for_status()
        except Exception as exc:
            logger.error("SAFLII search request failed: %s", exc)
            return []

        cases = self._parse_results(response.text, max_results)
        enriched = []
        for case in cases:
            time.sleep(self.rate_limit_delay)
            case = self._fetch_full_text(case)
            enriched.append(case)
            if len(enriched) >= max_results:
                break

        return enriched

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _build_params(
        self, keyword: str, start_date: str, end_date: str, court: str
    ) -> dict:
        params = {
            "query": keyword,
            "method": "boolean",
            "results": 40,
            "format": "long",
            "mask_path": "za",
        }
        if court:
            params["mask_path"] = court
        if start_date:
            params["start_date"] = start_date.replace("-", "/")
        if end_date:
            params["end_date"] = end_date.replace("-", "/")
        return params

    def _parse_results(self, html: str, max_results: int) -> list:
        soup = BeautifulSoup(html, "lxml")
        results = []
        links = soup.select("a[href*='/za/cases/']")

        seen_urls = set()
        for link in links:
            href = link.get("href", "")
            if href in seen_urls:
                continue
            seen_urls.add(href)

            url = href if href.startswith("http") else f"{SAFLII_BASE}{href}"
            title = link.get_text(strip=True)
            if not title or len(title) < 5:
                continue

            case = {
                "id": self._url_to_id(url),
                "title": title,
                "court": self._infer_court(url),
                "date": self._infer_date(link),
                "year": None,
                "summary": "",
                "url": url,
                "full_text": "",
                "keywords": [],
                "source": "SAFLII",
            }
            # Attempt to extract date text near the link
            parent_text = (
                link.parent.get_text(separator=" ", strip=True) if link.parent else ""
            )
            case["date"] = self._extract_date(parent_text) or case["date"]
            if case["date"]:
                try:
                    case["year"] = int(case["date"][:4])
                except (ValueError, TypeError):
                    pass

            results.append(case)
            if len(results) >= max_results * 2:
                break

        return results

    def _fetch_full_text(self, case: dict) -> dict:
        """Fetches the case detail page to obtain full text and a richer summary."""
        try:
            resp = self.session.get(case["url"], timeout=self.timeout)
            resp.raise_for_status()
            soup = BeautifulSoup(resp.text, "lxml")
            body = soup.find("div", {"id": "content"}) or soup.find("body")
            if body:
                text = body.get_text(separator="\n", strip=True)
                case["full_text"] = text[:50000]
                # Build a brief summary from the first meaningful paragraph
                paragraphs = [
                    p.strip()
                    for p in text.split("\n")
                    if len(p.strip()) > 80
                ]
                case["summary"] = " ".join(paragraphs[:3])[:600] if paragraphs else ""
        except Exception as exc:
            logger.debug("Could not fetch full text for %s: %s", case["url"], exc)
        return case

    # ------------------------------------------------------------------
    # Static / class-level utilities
    # ------------------------------------------------------------------

    @staticmethod
    def _url_to_id(url: str) -> str:
        return (
            url.replace("https://", "")
            .replace("http://", "")
            .replace("/", "_")
            .replace(".", "_")
            .strip("_")[:80]
        )

    @staticmethod
    def _infer_court(url: str) -> str:
        court_map = {
            "ZACC": "Constitutional Court",
            "ZASCA": "Supreme Court of Appeal",
            "ZAGPJHC": "Gauteng High Court",
            "ZAWCHC": "Western Cape High Court",
            "ZAKZPHC": "KwaZulu-Natal High Court",
            "ZAECGHC": "Eastern Cape High Court",
            "ZALMPPHC": "Limpopo High Court",
            "ZAFSHC": "Free State High Court",
            "ZALC": "Labour Court",
            "ZALAC": "Labour Appeal Court",
            "ZASHE": "Supreme Court of High Court",
        }
        for code, name in court_map.items():
            if code in url.upper():
                return name
        return "South African Court"

    @staticmethod
    def _infer_date(link) -> str:
        """Try to extract a date from surrounding HTML context."""
        try:
            parent = link.find_parent(["td", "li", "p", "div"])
            if parent:
                text = parent.get_text()
                for fmt in ("%d %B %Y", "%B %Y", "%Y"):
                    try:
                        from dateutil import parser as dp
                        dt = dp.parse(text, fuzzy=True)
                        return dt.strftime("%Y-%m-%d")
                    except Exception:
                        pass
        except Exception:
            pass
        return ""

    @staticmethod
    def _extract_date(text: str) -> str:
        """Extract ISO date from a string using dateutil."""
        try:
            from dateutil import parser as dp
            dt = dp.parse(text, fuzzy=True)
            if 1990 <= dt.year <= datetime.now().year:
                return dt.strftime("%Y-%m-%d")
        except Exception:
            pass
        return ""
