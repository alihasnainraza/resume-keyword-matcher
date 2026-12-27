"""Core matching engine for the Resume Keyword Matcher.

Honest technique note: this is keyword matching, not a trained model.
It finds known skill terms (see ``skills.py``) plus the most frequent
meaningful words in the job description, then checks which of them also
appear in the resume. The match score is simply::

    matched_keywords / total_job_keywords * 100

That mirrors how simple applicant-tracking systems (ATS) scan resumes,
and every result is fully explainable: you see exactly which keywords
matched and which are missing.
"""

from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass, field

from .skills import ALL_SKILLS, STOPWORDS

_WORD_RE = re.compile(r"[a-z0-9][a-z0-9+#.\-]*")


def normalize(text: str) -> str:
    """Lowercase text and collapse whitespace for phrase matching."""
    return re.sub(r"\s+", " ", text.lower()).strip()


def tokenize(text: str) -> list[str]:
    """Split text into lowercase word tokens."""
    return [token.strip(".-") for token in _WORD_RE.findall(text.lower())
            if token.strip(".-")]


def find_skills(text: str) -> list[str]:
    """Return known skill terms present in *text*, in lexicon order."""
    haystack = f" {normalize(text)} "
    found: list[str] = []
    for skill in ALL_SKILLS:
        # Word-boundary-ish check that also works for c++, node.js, etc.
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
        if re.search(pattern, haystack):
            found.append(skill)
    return found


def frequent_keywords(text: str, limit: int = 15) -> list[str]:
    """Most frequent meaningful words in *text* (stopwords removed)."""
    counts = Counter(
        token for token in tokenize(text)
        if token not in STOPWORDS and len(token) > 2 and not token.isdigit()
    )
    return [word for word, count in counts.most_common(limit) if count >= 2]


@dataclass(frozen=True)
class MatchResult:
    """Outcome of comparing one resume against one job description."""

    score: float  # 0-100
    matched: tuple[str, ...]
    missing: tuple[str, ...]
    job_keywords: tuple[str, ...]
    resume_skills: tuple[str, ...] = field(default_factory=tuple)

    @property
    def verdict(self) -> str:
        if self.score >= 75:
            return "Strong match"
        if self.score >= 50:
            return "Good match"
        if self.score >= 25:
            return "Partial match"
        return "Weak match"

    def to_dict(self) -> dict:
        return {
            "score": round(self.score, 1),
            "verdict": self.verdict,
            "matched_keywords": list(self.matched),
            "missing_keywords": list(self.missing),
            "job_keywords": list(self.job_keywords),
            "resume_skills": list(self.resume_skills),
        }


def match(resume_text: str, job_text: str) -> MatchResult:
    """Compare *resume_text* with *job_text* and return a MatchResult.

    Job keywords = known skills mentioned in the job description, plus
    its frequent meaningful words that are not already known skills.
    """
    if not resume_text.strip():
        raise ValueError("Resume text is empty.")
    if not job_text.strip():
        raise ValueError("Job description text is empty.")

    found = find_skills(job_text)
    # Drop a skill already covered by a longer phrase ("api" inside
    # "rest api") so one requirement is not counted twice.
    job_skills = [
        skill for skill in found
        if not any(skill != other and skill in other.split()
                   for other in found)
    ]
    # Words already covered by a multi-word skill (e.g. "machine" inside
    # "machine learning") should not be counted a second time.
    covered = {word for skill in job_skills for word in skill.split()}
    extra = [w for w in frequent_keywords(job_text)
             if w not in job_skills and w not in covered]
    job_keywords = tuple(job_skills + extra)

    resume_skills = find_skills(resume_text)
    resume_tokens = set(tokenize(resume_text))
    resume_normalized = f" {normalize(resume_text)} "

    matched: list[str] = []
    missing: list[str] = []
    for keyword in job_keywords:
        if " " in keyword or any(c in keyword for c in "+#."):
            present = bool(
                re.search(
                    r"(?<![a-z0-9])" + re.escape(keyword) + r"(?![a-z0-9])",
                    resume_normalized,
                )
            )
        else:
            present = keyword in resume_tokens
        (matched if present else missing).append(keyword)

    score = (len(matched) / len(job_keywords) * 100) if job_keywords else 0.0
    return MatchResult(
        score=score,
        matched=tuple(matched),
        missing=tuple(missing),
        job_keywords=job_keywords,
        resume_skills=tuple(resume_skills),
    )
