"""
NLP summarizer for legal case text using sumy.
Falls back gracefully when sumy or NLTK are unavailable.
"""

import logging
import re

logger = logging.getLogger(__name__)

LEGAL_KEYWORDS = [
    "held", "court", "judgment", "ruling", "found", "principle", "right",
    "constitution", "act", "section", "statute", "liable", "liability",
    "damages", "order", "appeal", "dismiss", "uphold", "constitutional",
    "unlawful", "proportionality", "balancing", "ratio", "obiter",
    "plaintiff", "defendant", "applicant", "respondent", "accused",
    "conviction", "sentence", "remedy", "interdict", "declaration",
]

try:
    import nltk
    # Only download NLTK data packages when not already present
    for pkg, path in (
        ("punkt", "tokenizers/punkt"),
        ("punkt_tab", "tokenizers/punkt_tab"),
        ("stopwords", "corpora/stopwords"),
    ):
        try:
            nltk.data.find(path)
        except LookupError:
            try:
                nltk.download(pkg, quiet=True)
            except Exception:
                pass
    NLTK_AVAILABLE = True
except ImportError:
    NLTK_AVAILABLE = False

try:
    from sumy.parsers.plaintext import PlaintextParser
    from sumy.nlp.tokenizers import Tokenizer
    from sumy.summarizers.lsa import LsaSummarizer
    from sumy.nlp.stemmers import Stemmer
    from sumy.utils import get_stop_words
    SUMY_AVAILABLE = True
except ImportError:
    SUMY_AVAILABLE = False


class CaseSummarizer:
    """Summarizes legal case text using LSA (sumy) with a sentence-based fallback."""

    def __init__(self, language: str = "english"):
        self.language = language
        self._summarizer = None
        if SUMY_AVAILABLE and NLTK_AVAILABLE:
            try:
                stemmer = Stemmer(language)
                self._summarizer = LsaSummarizer(stemmer)
                self._summarizer.stop_words = get_stop_words(language)
            except Exception as exc:
                logger.warning("Could not initialise sumy LsaSummarizer: %s", exc)

    def summarize(self, text: str, sentences: int = 5) -> str:
        """
        Return a summary of *text* as a string of *sentences* sentences.

        Uses sumy LSA when available; falls back to the first *sentences*
        non-trivial sentences in the text.
        """
        if not text or len(text.strip()) < 50:
            return text.strip()

        if self._summarizer is not None:
            try:
                parser = PlaintextParser.from_string(
                    text, Tokenizer(self.language)
                )
                result = self._summarizer(parser.document, sentences)
                summary = " ".join(str(s) for s in result)
                if summary.strip():
                    return summary.strip()
            except Exception as exc:
                logger.debug("sumy summarization failed, using fallback: %s", exc)

        return self._fallback_summary(text, sentences)

    def extract_key_principles(self, text: str) -> list:
        """
        Extract sentences that contain legal keywords and likely state a principle.

        Returns a list of up to 10 principle strings.
        """
        if not text:
            return []

        sentences = self._split_sentences(text)
        principles = []
        keyword_pattern = re.compile(
            r"\b(" + "|".join(re.escape(k) for k in LEGAL_KEYWORDS) + r")\b",
            re.IGNORECASE,
        )

        for sentence in sentences:
            s = sentence.strip()
            if len(s) < 40:
                continue
            matches = keyword_pattern.findall(s)
            # Require at least two distinct legal keywords
            if len(set(m.lower() for m in matches)) >= 2:
                principles.append(s)
            if len(principles) >= 10:
                break

        return principles

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _fallback_summary(self, text: str, n: int) -> str:
        sentences = self._split_sentences(text)
        selected = [s.strip() for s in sentences if len(s.strip()) > 50][:n]
        return " ".join(selected)

    @staticmethod
    def _split_sentences(text: str) -> list:
        if NLTK_AVAILABLE:
            try:
                return nltk.sent_tokenize(text)
            except Exception:
                pass
        # Regex-based fallback sentence splitter
        return re.split(r"(?<=[.!?])\s+(?=[A-Z])", text)
