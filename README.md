# 📄 Resume Keyword Matcher

Give it a **resume** and a **job description**, and it tells you the
**keyword match score**, which keywords matched, and which important
ones are **missing** from the resume.

Built by **Ali Hasnain Raza**, BS Artificial Intelligence student at
the University of Southern Punjab, Pakistan. Day 3 of my daily AI
project series.

## How it works

Honest note: this is **keyword matching**, not a trained
machine-learning model. It mirrors how simple applicant-tracking
systems (ATS) scan resumes, in four steps:

1. **Extract job keywords** — known skill terms (Python, machine
   learning, Docker, …) found in the job description, plus its most
   frequent meaningful words.
2. **Scan the resume** — the same skills and words are looked up in
   the resume text, including multi-word phrases like
   "machine learning" and special names like `C++` or `Node.js`.
3. **Score** — `matched keywords ÷ total job keywords × 100`.
4. **Explain** — the result lists every matched and missing keyword,
   so you know exactly what to improve.

It uses only the Python standard library: fast, free, no API key.

## Run it

```bash
# Built-in demo (sample resume + sample job)
PYTHONPATH=src python -m resume_matcher.cli --demo

# Your own files
PYTHONPATH=src python -m resume_matcher.cli \
    --resume examples/resume.txt --job examples/job.txt

# Machine-readable output
PYTHONPATH=src python -m resume_matcher.cli --demo --json
```

Example output:

```text
Match score: 56% — Good match
Matched (5): python, machine learning, git, github, communication
Missing (4): data analysis, pandas, numpy, problem solving
Tip: if you genuinely have these skills, add the exact keywords to
your resume — ATS software looks for them.
```

## Run the tests

```bash
python -m unittest discover tests -v
```

13 tests, all passing.

## Project structure

```text
resume-keyword-matcher/
├── requirements.txt          # no dependencies — standard library only
├── examples/                 # sample resume.txt and job.txt
├── src/resume_matcher/
│   ├── core.py               # tokenizer, keyword extraction, scoring
│   ├── skills.py             # known skill terms + stopwords
│   └── cli.py                # command-line interface
├── tests/test_core.py
└── content/content_pack.md   # voiceover script + social post drafts
```

## Limitations

- Plain text input only (no PDF/DOCX parsing yet).
- It checks whether keywords are present, not how much real
  experience stands behind them — never add a skill you do not have.
- English text, and only skills in the built-in list are recognised
  as skills (frequent job words are still counted).

## Roadmap

- [ ] Read PDF resumes directly
- [ ] Weight keywords by how often the job mentions them
- [ ] Suggest resume bullet points for missing keywords
- [ ] Simple web interface

## Connect

- GitHub: https://github.com/alihasnainraza
