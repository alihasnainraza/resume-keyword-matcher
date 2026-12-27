"""Known skill keywords, grouped by category.

The matcher looks for these terms (including multi-word phrases such as
"machine learning") in both the resume and the job description. Keeping
the list in its own module makes it easy to extend.
"""

from __future__ import annotations

SKILL_CATEGORIES: dict[str, tuple[str, ...]] = {
    "programming": (
        "python", "java", "javascript", "typescript", "c++", "c#", "go",
        "rust", "php", "ruby", "kotlin", "swift", "sql", "html", "css",
        "bash", "r",
    ),
    "ai_ml": (
        "machine learning", "deep learning", "artificial intelligence",
        "natural language processing", "nlp", "computer vision",
        "data science", "data analysis", "neural networks", "tensorflow",
        "pytorch", "scikit-learn", "pandas", "numpy", "opencv",
        "generative ai", "llm", "chatbot",
    ),
    "web": (
        "react", "angular", "vue", "node.js", "django", "flask",
        "fastapi", "rest api", "api", "frontend", "backend", "full stack",
        "wordpress",
    ),
    "tools": (
        "git", "github", "docker", "kubernetes", "linux", "aws", "azure",
        "google cloud", "firebase", "mongodb", "mysql", "postgresql",
        "excel", "power bi", "tableau", "figma",
    ),
    "soft_skills": (
        "communication", "teamwork", "leadership", "problem solving",
        "time management", "presentation", "critical thinking",
        "collaboration", "adaptability",
    ),
}

# Flat, de-duplicated view used by the matcher.
ALL_SKILLS: tuple[str, ...] = tuple(
    dict.fromkeys(
        skill for skills in SKILL_CATEGORIES.values() for skill in skills
    )
)

# Common English words that carry no skill signal. Used when extracting
# frequent keywords from a job description.
STOPWORDS: frozenset[str] = frozenset(
    """
    a an the and or but if then else for of on in to with at by from as is
    are was were be been being have has had do does did will would shall
    should can could may might must we you he she they it this that these
    those our your their its who whom which what when where why how all
    any both each few more most other some such no nor not only own same
    so than too very just about into over after before between through
    during out up down off again further once here there job work working
    experience years year role team candidate required requirements
    preferred plus strong good excellent ability able including etc
    responsibilities qualifications skills knowledge understanding
    """.split()
)
