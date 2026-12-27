"""Command-line interface for the Resume Keyword Matcher.

Examples:
    PYTHONPATH=src python -m resume_matcher.cli --demo
    PYTHONPATH=src python -m resume_matcher.cli \
        --resume examples/resume.txt --job examples/job.txt
    PYTHONPATH=src python -m resume_matcher.cli --demo --json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .core import MatchResult, match

DEMO_RESUME = """\
Ali Hasnain Raza — BS Artificial Intelligence student.
Skills: Python, machine learning basics, Git, GitHub, SQL, HTML, CSS.
Projects: AI PDF Chatbot, Sentiment Analyzer built with Python.
Strong communication and teamwork; presented projects at university.
"""

DEMO_JOB = """\
We are hiring a Junior AI Developer. You will build machine learning
features in Python, work with data analysis using pandas and numpy,
and ship code with Git and GitHub. Good communication and problem
solving skills are required. Python and machine learning are at the
core of this role.
"""


def format_result(result: MatchResult) -> str:
    lines = [
        f"Match score: {result.score:.0f}% — {result.verdict}",
        f"Matched ({len(result.matched)}): "
        + (", ".join(result.matched) or "none"),
        f"Missing ({len(result.missing)}): "
        + (", ".join(result.missing) or "none"),
    ]
    if result.missing:
        lines.append(
            "Tip: if you genuinely have these skills, add the exact "
            "keywords to your resume — ATS software looks for them."
        )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Compare a resume against a job description "
                    "and report the keyword match score."
    )
    parser.add_argument("--resume", type=Path, help="Path to resume .txt file")
    parser.add_argument("--job", type=Path, help="Path to job description .txt file")
    parser.add_argument("--demo", action="store_true",
                        help="Run with the built-in sample resume and job")
    parser.add_argument("--json", action="store_true",
                        help="Print machine-readable JSON")
    args = parser.parse_args(argv)

    if args.demo:
        resume_text, job_text = DEMO_RESUME, DEMO_JOB
    elif args.resume and args.job:
        try:
            resume_text = args.resume.read_text(encoding="utf-8")
            job_text = args.job.read_text(encoding="utf-8")
        except OSError as exc:
            print(f"Error: could not read file — {exc}", file=sys.stderr)
            return 1
    else:
        parser.error("use --demo, or give both --resume and --job")

    try:
        result = match(resume_text, job_text)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(result.to_dict(), indent=2))
    else:
        print(format_result(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
