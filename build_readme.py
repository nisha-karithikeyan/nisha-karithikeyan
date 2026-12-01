"""Builds README.md for github.com/nisha-karithikeyan with one consistent badge style."""
from pathlib import Path
from urllib.parse import quote

USER = "nisha-karithikeyan"
PORTFOLIO = f"https://{USER}.github.io"                 # replace if the portfolio lives elsewhere
LEETCODE = f"https://leetcode.com/u/{USER}/"            # replace with her real LeetCode username
LINKEDIN = "https://www.linkedin.com/in/nisha-karthikeyan/"
EMAIL = "nishakarithikeyan@gmail.com"
REPO = f"https://github.com/{USER}"


def badge(label, logo=None, style="flat-square", color="13233A"):
    text = quote(label.replace("-", "--").replace("_", "__"))
    url = f"https://img.shields.io/badge/{text}-{color}?style={style}"
    if logo:
        url += f"&logo={logo}&logoColor=5EEAD4"
    return f'<img src="{url}" alt="{label}">'


def badges(*items):
    return " ".join(badge(*i) if isinstance(i, tuple) else badge(i) for i in items)


def icons(ids, alt, size=40):
    return f'<img src="https://skillicons.dev/icons?i={ids}&theme=dark" height="{size}" alt="{alt}">'


def heading(icon, text):
    return f'## <img src="./assets/icons/{icon}.svg" width="28" height="28" align="top" alt=""> {text}'



contact = " ".join([
    f'<a href="{PORTFOLIO}">{badge("Portfolio", "googlechrome", "for-the-badge")}</a>',
    f'<a href="{LINKEDIN}">{badge("LinkedIn", None, "for-the-badge")}</a>',
    f'<a href="mailto:{EMAIL}">{badge("Email", "gmail", "for-the-badge")}</a>',
    f'<a href="{LEETCODE}">{badge("LeetCode", "leetcode", "for-the-badge")}</a>',
    badge("Chennai, India", "googlemaps", "for-the-badge"),
])

build_cells = [
    ("Backend systems", icons("python,django,fastapi,postgres,redis", "Python, Django, FastAPI, PostgreSQL, Redis", 36),
     "APIs, data models and background jobs that stay correct under retries, load and partial failure."),
    ("AI applications", icons("python,tensorflow", "Python, TensorFlow", 36) + " " + badges(("Gemini", "googlegemini"), ("Ollama", "ollama")),
     "LLM extraction, RAG and safety tooling, measured with labelled data instead of judged by eye."),
    ("Product frontends", icons("angular,react,ts,tailwind", "Angular, React, TypeScript, Tailwind CSS", 36),
     "Production screens with reusable components, mobile layouts and clear empty and error states."),
]
build_table = "<table>\n<tr>\n" + "\n".join(
    f'<td width="33%" valign="top">\n<h4>{t}</h4>\n<p>{ic}</p>\n<p>{d}</p>\n</td>' for t, ic, d in build_cells
) + "\n</tr>\n</table>"

stack_rows = [
    ("Languages", icons("python,ts,js,html,css,bash", "Python, TypeScript, JavaScript, HTML, CSS, Bash"), badges(("SQL", "postgresql"))),
    ("Backend and APIs", icons("django,fastapi", "Django, FastAPI"),
     badges(("REST", "fastapi"), ("OpenAPI", "openapiinitiative"), ("JWT auth", "jsonwebtokens"), ("Celery", "celery"), ("SQLAlchemy", "sqlalchemy"))),
    ("Frontend", icons("angular,react,ts,tailwind,vite", "Angular, React, TypeScript, Tailwind CSS, Vite"),
     badges(("Responsive design", "css"), ("Chart.js", "chartdotjs"), ("Monaco Editor", "visualstudiocode"))),
    ("Data", icons("postgres,redis,sqlite", "PostgreSQL, Redis, SQLite"),
     badges("Indexing and query plans", "Transactions", "Migrations", ("Pandas", "pandas"))),
    ("Cloud and DevOps", icons("aws,docker,githubactions,linux,git,github", "AWS, Docker, GitHub Actions, Linux, Git, GitHub"),
     badges(("Netlify", "netlify"), ("Railway", "railway"), "EC2 · RDS · S3 · CloudWatch")),
    ("Testing and quality", icons("postman", "Postman", 40),
     badges(("pytest", "pytest"), ("Jest", "jest"), "Hypothesis", "Locust", "Integration tests", "Code review")),
    ("Security", "",
     badges(("OWASP Top 10", "owasp"), ("Semgrep", "semgrep"), "Bandit", "pip-audit", "Secret scanning", "Least privilege")),
    ("AI and ML", icons("tensorflow", "TensorFlow"),
     badges(("Gemini API", "googlegemini"), ("Ollama", "ollama"), ("Keras", "keras"), "RAG", "Structured outputs", "Precision and recall evaluation", "OCR")),
    ("Optimisation and geometry", "",
     badges(("NumPy", "numpy"), "Shapely", ("OR-Tools", "google"), "Set cover", "Greedy vs exact ILP")),
    ("Data apps", "", badges(("Streamlit", "streamlit"), "Matplotlib", "ReportLab")),
]
stack_table = "<table>\n" + "\n".join(
    f'<tr>\n<td width="190"><b>{name}</b></td>\n<td>{ic}{"<br>" if ic else ""}{bd}</td>\n</tr>' for name, ic, bd in stack_rows
) + "\n</table>"



strengths = """| Strength | What it looks like in practice |
| --- | --- |
| **API design** | Clean REST contracts with validation, pagination, consistent errors, authentication and role-based access |
| **Database performance** | Schema design, composite indexes, query-plan analysis, transactions and safe migrations in PostgreSQL |
| **Reliable background work** | Job queues with retries, exponential backoff, dead-letter handling and idempotent processing |
| **Testing** | Unit, integration and API tests with pytest and Jest, plus property-based fuzzing and load testing |
| **Security** | Input validation, parameterised queries, secret management, least privilege and OWASP-aware code review |
| **Applied AI** | LLM integration with structured outputs, schema validation, RAG and precision and recall evaluation |
| **Cloud delivery** | Dockerised services, GitHub Actions CI/CD and deployment on AWS (EC2, RDS, S3) |
| **Frontend craft** | Reusable Angular and React components, responsive layouts and clear empty, error and permission states |
| **Problem solving** | Data structures, algorithms and optimisation, including greedy vs exact approaches and complexity trade-offs |"""

experience = """| Role | Company | Period | What I delivered |
| --- | --- | --- | --- |
| **Software Engineer** | Xenovex Technologies, Chennai | Mar 2026 – present | Built a full government platform end to end in Django + PostgreSQL (about 50 pages in 16 days) · 15+ production Angular screens for a medical education platform, with reusable components and mobile layouts · Production fixes and releases on live client websites · Internal LLM knowledge-assistant R&D with Ollama |
| **Software Developer Intern** | Paragon Dynamics Info Systems, Chennai | Jun – Aug 2024 | Refactored a legacy Python codebase and traced recurring defects through logs and debug traces |
| **Junior Developer Intern** | MentorFox.io, Chennai | Feb – May 2024 | Reusable React components, REST integration and cross-browser responsive layouts |"""

education = f"""<table>
<tr>
<td width="50%" valign="top">
<h4>B.Tech, Information Technology</h4>
<p>Meenakshi College of Engineering (Anna University), Chennai<br>2021 – 2025 · CGPA 8.6 / 10</p>
<p>{badges("Data Structures", "Algorithms", "OOP", "DBMS", "Operating Systems", "Computer Networks", "Software Engineering", "Distributed Systems", "Cloud Computing", "Machine Learning", "Information Security")}</p>
</td>
<td width="50%" valign="top">
<h4>Credentials</h4>
<p>{icons("aws", "AWS", 28)}&nbsp; <b>AWS Certified Cloud Practitioner</b></p>
<p><a href="{LEETCODE}">{badge("LeetCode practice", "leetcode")}</a> Arrays, graphs, trees, sliding window, DP</p>
<p>{badge("English: professional working proficiency")}</p>
</td>
</tr>
</table>"""


def card(path, alt, width):
    base = f"./profile-summary-card-output"
    return f"""<picture>
  <source media="(prefers-color-scheme: dark)" srcset="{base}/github_dark/{path}">
  <source media="(prefers-color-scheme: light)" srcset="{base}/github/{path}">
  <img src="{base}/github_dark/{path}" width="{width}" alt="{alt}">
</picture>"""


activity = f"""<p align="center">
{card("0-profile-details.svg", "GitHub profile details and contribution history", "100%")}
</p>
<p align="center">
{card("3-stats.svg", "GitHub stats", "49%")}
{card("1-repos-per-language.svg", "Repositories per language", "49%")}
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/{USER}/{USER}/output/github-snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/{USER}/{USER}/output/github-snake.svg">
  <img src="https://raw.githubusercontent.com/{USER}/{USER}/output/github-snake-dark.svg" width="100%" alt="Contribution graph animation">
</picture>"""

readme = f"""<!--
  Profile README for github.com/{USER}
  Assets live in ./assets; activity cards and the contribution snake are generated by the workflows in .github/workflows.
  Before publishing, check the portfolio and LeetCode URLs at the top of build_readme.py.
-->

<a href="{PORTFOLIO}">
  <img src="./assets/header.svg" width="100%" alt="Nisha Karthikeyan, Software Engineer at Xenovex Technologies. Python backends, AI applications and full-stack products.">
</a>

<p align="center">
{contact}
</p>

{heading("about", "About me")}

<img src="./assets/terminal.svg" width="100%" alt="Terminal: whoami returns Nisha Karthikeyan, software engineer at Xenovex Technologies, Chennai. Focus: backend systems in Python, Django and FastAPI; AI applications with LLMs, RAG and measured accuracy; production frontends in Angular and React. Motto: build it right, test it hard, ship it clean.">

I build software that keeps working after launch day. At **Xenovex Technologies** I've built a full government platform end to end and 15+ production screens used daily by students, professors and administrators.

Three things I hold my work to:

- **Correct under pressure.** Idempotent jobs, transactions and retries, with tests for the failure paths, not only the happy path.
- **AI you can check.** Structured outputs, schema validation, source snippets and precision and recall on labelled data.
- **Easy to hand over.** Every repository has a README, an architecture diagram, setup steps, tests and known limitations.

{heading("build", "What I build")}

{build_table}

{heading("stack", "Tech stack")}

{stack_table}

{heading("architecture", "Engineering strengths")}

{strengths}

{heading("experience", "Experience")}

{experience}

{heading("education", "Education and credentials")}

{education}

{heading("activity", "GitHub activity")}

{activity}

<a href="mailto:{EMAIL}">
  <img src="./assets/footer.svg" width="100%" alt="Thanks for stopping by. Let's build something reliable. {EMAIL}">
</a>
"""

Path(__file__).with_name("README.md").write_text(readme)
print("README.md written,", len(readme.splitlines()), "lines")
