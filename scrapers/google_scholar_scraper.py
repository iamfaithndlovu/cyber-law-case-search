"""
Google Scholar scraper for South African case law.
Searches scholar.google.com/scholar with South Africa jurisdiction filters.
"""

import time
import logging
from urllib.parse import urlencode

try:
    import requests
    from bs4 import BeautifulSoup
    SCRAPING_AVAILABLE = True
except ImportError:
    SCRAPING_AVAILABLE = False

logger = logging.getLogger(__name__)

SCHOLAR_BASE = "https://scholar.google.com"
SEARCH_URL = f"{SCHOLAR_BASE}/scholar"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-ZA,en;q=0.9",
    "Referer": "https://scholar.google.com/",
}


class GoogleScholarScraper:
    """Scrapes South African legal cases from Google Scholar."""

    def __init__(self, timeout: int = 15, rate_limit_delay: float = 3.0):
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
        Search Google Scholar for South African legal cases.

        Args:
            keyword: Search terms.
            start_date: ISO date string YYYY-MM-DD (optional).
            end_date: ISO date string YYYY-MM-DD (optional).
            court: Court filter appended to query (optional).
            max_results: Maximum number of results to return.

        Returns:
            List of case dicts.
        """
        if not SCRAPING_AVAILABLE or self.session is None:
            logger.warning("Scraping libraries not available; returning empty list.")
            return []

        query = f"{keyword} South Africa law"
        if court:
            query += f" {court}"

        params = {"q": query, "hl": "en", "as_sdt": "2006"}
        if start_date:
            try:
                params["as_ylo"] = start_date[:4]
            except Exception:
                pass
        if end_date:
            try:
                params["as_yhi"] = end_date[:4]
            except Exception:
                pass

        try:
            time.sleep(self.rate_limit_delay)
            response = self.session.get(
                SEARCH_URL, params=params, timeout=self.timeout
            )
            response.raise_for_status()
        except Exception as exc:
            logger.error("Google Scholar search request failed: %s", exc)
            return []

        return self._parse_results(response.text, max_results)

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _parse_results(self, html: str, max_results: int) -> list:
        soup = BeautifulSoup(html, "lxml")
        results = []

        for item in soup.select(".gs_r.gs_or.gs_scl"):
            try:
                title_tag = item.select_one(".gs_rt a")
                if not title_tag:
                    continue
                title = title_tag.get_text(strip=True)
                url = title_tag.get("href", "")

                snippet_tag = item.select_one(".gs_rs")
                snippet = snippet_tag.get_text(strip=True) if snippet_tag else ""

                meta_tag = item.select_one(".gs_a")
                meta = meta_tag.get_text(strip=True) if meta_tag else ""

                date = self._extract_year(meta)
                court_name = self._infer_court(title + " " + meta)

                case = {
                    "id": self._url_to_id(url),
                    "title": title,
                    "court": court_name,
                    "date": date,
                    "year": int(date[:4]) if date else None,
                    "summary": snippet[:800],
                    "url": url,
                    "full_text": snippet,
                    "keywords": [],
                    "source": "Google Scholar",
                }
                results.append(case)
                if len(results) >= max_results:
                    break
            except Exception as exc:
                logger.debug("Error parsing Scholar result: %s", exc)
                continue

        return results

    # ------------------------------------------------------------------
    # Utilities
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
    def _extract_year(text: str) -> str:
        import re
        match = re.search(r"\b(19|20)\d{2}\b", text)
        if match:
            return f"{match.group()}-01-01"
        return ""

    @staticmethod
    def _infer_court(text: str) -> str:
        text_lower = text.lower()
        if "constitutional court" in text_lower:
            return "Constitutional Court"
        if "supreme court of appeal" in text_lower or "sca" in text_lower:
            return "Supreme Court of Appeal"
        if "high court" in text_lower:
            if "gauteng" in text_lower or "johannesburg" in text_lower or "pretoria" in text_lower:
                return "Gauteng High Court"
            if "western cape" in text_lower or "cape town" in text_lower:
                return "Western Cape High Court"
            if "kwazulu" in text_lower or "durban" in text_lower:
                return "KwaZulu-Natal High Court"
            return "High Court"
        if "labour" in text_lower:
            return "Labour Court"
        if "magistrate" in text_lower:
            return "Magistrates Court"
        return "South African Court"
