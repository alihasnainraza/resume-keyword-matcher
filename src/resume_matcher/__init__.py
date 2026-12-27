"""Resume Keyword Matcher — resume vs job description keyword scoring."""

from .core import MatchResult, find_skills, frequent_keywords, match, tokenize

__all__ = [
    "MatchResult",
    "find_skills",
    "frequent_keywords",
    "match",
    "tokenize",
]
__version__ = "1.0.0"
